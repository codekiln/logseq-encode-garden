#!/usr/bin/env python3
"""Remove the audio clips hidden in a Live Set's take lanes.

Usage: clear_takes.py <file.als> [--dry-run]

A take lane holds a track's earlier recordings. They don't play, but every Set
made from a template inherits them, and their files get copied and backed up
with each project. This removes each <AudioClip> inside a <TakeLanes> block and
leaves everything else as it was: clips on the main lanes and in Session view,
devices, and MIDI takes. The lanes themselves stay, empty.

The file keeps its format: gzip in, gzip out; plain XML in, plain XML out.
Prints the recordings referenced before and after.
"""

import gzip
import re
import sys
from pathlib import Path

TOKEN = re.compile(r"<TakeLanes>|</TakeLanes>|[ \t]*<AudioClip [^>]*>|</AudioClip>\n?")
SAMPLE = re.compile(r'<SampleRef>.*?<RelativePathType Value="(\d+)" />.*?<RelativePath Value="([^"]*)" />', re.S)


def read(path):
    data = path.read_bytes()
    packed = data[:2] == b"\x1f\x8b"
    return (gzip.decompress(data) if packed else data).decode("utf-8"), packed


def recordings(xml):
    """Sample files other than Core Library, Pack and built-in ones."""
    return {rel for kind, rel in SAMPLE.findall(xml) if kind not in ("5", "7")}


def clear(xml):
    out, depth, skip_from, last, removed = [], 0, None, 0, 0
    for match in TOKEN.finditer(xml):
        token = match.group(0).strip()
        if token == "<TakeLanes>":
            depth += 1
        elif token == "</TakeLanes>":
            depth -= 1
        elif token.startswith("<AudioClip ") and depth > 0 and skip_from is None:
            out.append(xml[last:match.start()])
            skip_from = match.start()
        elif token == "</AudioClip>" and skip_from is not None:
            last = match.end()
            skip_from = None
            removed += 1
    if skip_from is not None or depth != 0:
        raise ValueError("unbalanced <TakeLanes> or <AudioClip> tags; file left unchanged")
    out.append(xml[last:])
    return "".join(out), removed


def main(argv):
    args = [a for a in argv[1:] if a != "--dry-run"]
    if len(args) != 1:
        print(__doc__.strip().splitlines()[2], file=sys.stderr)
        return 2
    path = Path(args[0])
    xml, packed = read(path)
    cleaned, removed = clear(xml)
    before, after = recordings(xml), recordings(cleaned)
    print(f"{path.name}: removed {removed} take-lane clip(s); recordings {len(before)} -> {len(after)}")
    for rel in sorted(after):
        print(f"  still referenced: {rel}")
    if "--dry-run" not in argv and removed:
        data = cleaned.encode("utf-8")
        path.write_bytes(gzip.compress(data) if packed else data)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
