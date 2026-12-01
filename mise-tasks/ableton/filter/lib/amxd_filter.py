#!/usr/bin/env python3
"""Git clean/smudge filter for Max for Live devices (.amxd).

    python3 amxd_filter.py clean   < device.amxd  > device.txt
    python3 amxd_filter.py smudge  < device.txt   > device.amxd

clean writes a text form: a manifest of JSON lines, then each file the device
holds under a label line, as text when it is UTF-8 with no NUL inside,
otherwise as base64. smudge rebuilds the .amxd and recomputes every length and
offset, so the patcher JSON can be edited by hand.

clean rebuilds the device from its own output before writing it. If the rebuild
differs from the input in any way, or the input isn't a device it can read
(an encrypted device, say), clean writes the input unchanged and warns on
stderr; `mise run ableton:filter:check` then refuses the staged file. smudge
passes through anything that isn't the text form, so a device stored as is
still checks out.

Layout read (all integers in chunk headers little-endian):
    "ampf" u32 4 <device type: aaaa mmmm iiii nagg natt>
    "meta" u32 4 <4 bytes>                 (absent in some old devices)
    "ptch" u32 n <n bytes>                 patcher JSON, or a frozen collective
A frozen collective (integers big-endian):
    "mx@c" u32 16 u64 footer_offset
    files back to back from offset 16
    "dlst" u32 size, then per file "dire" u32 size and fields
    type fnam sz32 of32 vers flag mdat, each a 4-char tag, u32 size, data
    some devices keep stale data after the dlst; it is kept as the trailer
Ableton's maxdevtools reads the same layout in maxdiff/amxd_textconv.py and
maxdiff/freezing_utils.py.
"""

import base64
import json
import sys

MAGIC = b"amxd-text v1\n"
BOUNDARY = b"\n@@amxd-entry "


def be(b):
    return int.from_bytes(b, "big")


class Unreadable(Exception):
    pass


# ---------------------------------------------------------------- parse ----

def read_chunks(data):
    chunks, pos = [], 0
    while pos < len(data):
        if pos + 8 > len(data):
            raise Unreadable("truncated chunk header")
        tag = data[pos:pos + 4]
        size = int.from_bytes(data[pos + 4:pos + 8], "little")
        body = data[pos + 8:pos + 8 + size]
        if len(body) != size:
            raise Unreadable("truncated chunk body")
        chunks.append((tag, body))
        pos += 8 + size
    if not chunks or chunks[0][0] != b"ampf":
        raise Unreadable("no ampf header")
    tags = [t for t, _ in chunks]
    if b"ciph" in tags:
        raise Unreadable("encrypted device")
    if tags.count(b"ptch") != 1:
        raise Unreadable("expected one ptch chunk")
    return chunks


def read_collective(ptch):
    if be(ptch[4:8]) != 16:
        raise Unreadable("unexpected collective header size")
    footer = be(ptch[8:16])
    f = ptch[footer:]
    if f[:4] != b"dlst":
        raise Unreadable("no dlst footer")
    dlst_size = be(f[4:8])
    q, entries = 8, []
    while q < dlst_size:
        if f[q:q + 4] != b"dire":
            raise Unreadable("expected dire")
        dsz = be(f[q + 4:q + 8])
        if dsz < 8:
            raise Unreadable("dire too short")
        r, fields = q + 8, []
        while r < q + dsz:
            tag = f[r:r + 4].decode("latin1")
            fs = be(f[r + 4:r + 8])
            if fs < 8:
                raise Unreadable("dire field too short")
            fields.append((tag, f[r + 8:r + fs]))
            r += fs
        if r != q + dsz:
            raise Unreadable("dire size mismatch")
        entries.append(fields)
        q += dsz
    if q != dlst_size:
        raise Unreadable("dlst size mismatch")
    trailer = f[dlst_size:]
    files, cur = [], 16
    for fields in entries:
        d = dict(fields)
        if [t for t, _ in fields] != ["type", "fnam", "sz32", "of32", "vers", "flag", "mdat"]:
            raise Unreadable("unexpected dire field order")
        off, size = be(d["of32"]), be(d["sz32"])
        if off != cur:
            raise Unreadable("files not back to back")
        files.append((d, ptch[off:off + size]))
        cur = off + size
    if cur != footer:
        raise Unreadable("gap before footer")
    return files, trailer


def encode_content(data):
    """Return (meta, text) for one file's contents."""
    stripped = data.rstrip(b"\0")
    nul = len(data) - len(stripped)
    try:
        stripped.decode("utf-8")
        # Text holding a label line would split into two entries on rebuild.
        ok = b"\0" not in stripped and BOUNDARY not in b"\n" + stripped
    except UnicodeDecodeError:
        ok = False
    if ok:
        return {"enc": "text", "nul": nul} if nul else {"enc": "text"}, stripped
    b64 = base64.encodebytes(data).rstrip(b"\n")
    return {"enc": "base64"}, b64


def clean_bytes(data):
    chunks = read_chunks(data)
    manifest, blocks = [], []
    for tag, body in chunks:
        if tag != b"ptch":
            manifest.append({"chunk": tag.decode("latin1"), "hex": body.hex()})
            continue
        if body[:4] == b"mx@c":
            files, trailer = read_collective(body)
            manifest.append({"chunk": "ptch", "form": "frozen",
                             "trailer": base64.b64encode(trailer).decode()})
            for i, (d, content) in enumerate(files, 1):
                meta, text = encode_content(content)
                name = d["fnam"].rstrip(b"\0").decode("latin1")
                entry = {"entry": i, "name": name,
                         "type": d["type"].decode("latin1"),
                         "fnam_pad": len(d["fnam"]) - len(d["fnam"].rstrip(b"\0")),
                         "vers": be(d["vers"]), "flag": be(d["flag"]),
                         "mdat": be(d["mdat"]), **meta}
                manifest.append(entry)
                blocks.append((i, name, text))
        else:
            meta, text = encode_content(body)
            manifest.append({"chunk": "ptch", "form": "patcher", **meta})
            blocks.append((1, "patcher", text))
    out = [MAGIC]
    for m in manifest:
        out.append(json.dumps(m, ensure_ascii=True, separators=(", ", ": ")).encode() + b"\n")
    for i, name, text in blocks:
        out.append(BOUNDARY[1:] + f"{i} {name}".encode("utf-8", "surrogateescape") + b"\n")
        out.append(text + b"\n")
    return b"".join(out)


# --------------------------------------------------------------- rebuild ---

def split_text(text):
    """Return (manifest, blocks) from a text form, or raise Unreadable."""
    if not text.startswith(MAGIC):
        raise Unreadable("not the text form")
    # The manifest ends with a newline, so every entry label follows a newline.
    parts = text[len(MAGIC) - 1:].split(BOUNDARY)
    manifest = [json.loads(line) for line in parts[0].splitlines() if line.strip()]
    blocks = [part.partition(b"\n")[2] for part in parts[1:]]
    if blocks:
        if not blocks[-1].endswith(b"\n"):
            raise Unreadable("text form must end with a newline")
        blocks[-1] = blocks[-1][:-1]
    return manifest, blocks


def decode_content(meta, text):
    if meta["enc"] == "text":
        return text + b"\0" * meta.get("nul", 0)
    return base64.decodebytes(text)


def smudge_bytes(text):
    manifest, blocks = split_text(text)
    out, bi, mi = [], 0, 0
    while mi < len(manifest):
        m = manifest[mi]
        mi += 1
        tag = m["chunk"].encode("latin1")
        if tag != b"ptch":
            body = bytes.fromhex(m["hex"])
        elif m["form"] == "patcher":
            body = decode_content(m, blocks[bi])
            bi += 1
        else:
            files = []
            while mi < len(manifest) and "entry" in manifest[mi]:
                files.append(manifest[mi])
                mi += 1
            datas, dires, off = [], [], 16
            for e in files:
                content = decode_content(e, blocks[bi])
                bi += 1
                name = e["name"].encode("latin1") + b"\0" * e["fnam_pad"]
                fields = [(b"type", e["type"].encode("latin1")), (b"fnam", name),
                          (b"sz32", len(content).to_bytes(4, "big")),
                          (b"of32", off.to_bytes(4, "big")),
                          (b"vers", e["vers"].to_bytes(4, "big")),
                          (b"flag", e["flag"].to_bytes(4, "big")),
                          (b"mdat", e["mdat"].to_bytes(4, "big"))]
                dire = b"".join(t + (8 + len(v)).to_bytes(4, "big") + v for t, v in fields)
                dires.append(b"dire" + (8 + len(dire)).to_bytes(4, "big") + dire)
                datas.append(content)
                off += len(content)
            dl = b"".join(dires)
            footer = b"dlst" + (8 + len(dl)).to_bytes(4, "big") + dl
            trailer = base64.b64decode(m["trailer"])
            body = (b"mx@c" + (16).to_bytes(4, "big") + off.to_bytes(8, "big")
                    + b"".join(datas) + footer + trailer)
        out.append(tag + len(body).to_bytes(4, "little") + body)
    if bi != len(blocks):
        raise Unreadable("more entries than the manifest lists")
    return b"".join(out)


# Errors a damaged device or text form can raise while it is read.
READ_ERRORS = (Unreadable, ValueError, KeyError, IndexError, TypeError, OverflowError)


# ------------------------------------------------------------------ main ---

def clean(data):
    if data.startswith(MAGIC):
        return data  # already the text form (a checkout without smudge)
    try:
        text = clean_bytes(data)
        if smudge_bytes(text) == data:
            return text
        reason = "rebuild differs from the original"
    except READ_ERRORS as err:
        reason = str(err) or type(err).__name__
    sys.stderr.write(f"amxd clean: stored unchanged ({reason})\n")
    return data


def smudge(data):
    if not data.startswith(MAGIC):
        return data
    try:
        return smudge_bytes(data)
    except READ_ERRORS as err:
        reason = str(err) or type(err).__name__
        sys.stderr.write(f"amxd smudge: checked out the text form unchanged ({reason})\n")
        return data


def main(argv):
    if len(argv) != 2 or argv[1] not in ("clean", "smudge"):
        sys.stderr.write("usage: amxd_filter.py clean|smudge < in > out\n")
        return 2
    data = sys.stdin.buffer.read()
    sys.stdout.buffer.write(clean(data) if argv[1] == "clean" else smudge(data))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
