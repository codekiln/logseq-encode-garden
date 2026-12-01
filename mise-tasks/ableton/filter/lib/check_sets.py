#!/usr/bin/env python3
"""Refuse Live files under assets/Ableton/Project/ that git would store wrongly.

Modes:
  --staged  check the staged blob (`git show :<path>`) of every staged file (pre-commit)
  --all     check the index blob of every tracked file (CI)

Live files are .als, .alc, .adg and .adv (any case). Checks on each blob:
  1. not gzip (starts with 1f 8b): the ableton clean filter did not run
  2. starts with `<?xml` (after an optional BOM and whitespace)
  3. does not contain the current $HOME
  4. no attribute value contains the current username, or a name listed in
     SET_LEAK_NAMES (comma separated), as a whole word

Other people's home folders, such as those in Ableton's factory presets, pass.

Max for Live devices are .amxd (any case). Checks on each blob:
  1. is the text form the amxd clean filter writes, and rebuilds a device
  2. is not frozen: a frozen device stays in the User Library
  3. does not contain the current $HOME
  4. no line contains the current username, or a name listed in
     SET_LEAK_NAMES, as a whole word

Each .dvc file under the same folder must name `remote: private`, so a
project's Samples/ never goes to the public bucket.

Output names the file, line and check, never the matched text, so CI logs stay clean.
Exit status: 0 if every file passes, 1 if any fails, 2 on usage or git errors.
"""

import getpass
import os
import re
import subprocess
import sys
from xml.sax.saxutils import unescape

import amxd_filter

PROJECT_ROOT = "assets/Ableton/Project/"
SET_EXTENSIONS = (".als", ".alc", ".adg", ".adv")
DEVICE_EXTENSION = ".amxd"
GZIP_MAGIC = b"\x1f\x8b"
ATTR_VALUE = re.compile(r'=\s*"([^"]*)"|=\s*\'([^\']*)\'')
PRIVATE_REMOTE = re.compile(r"^\s*remote:\s*['\"]?private['\"]?\s*$", re.MULTILINE)


def git(*args):
    result = subprocess.run(["git", *args], capture_output=True)
    if result.returncode != 0:
        sys.stderr.write(result.stderr.decode(errors="replace"))
        sys.exit(2)
    return result.stdout


def in_scope(path):
    return path.startswith(PROJECT_ROOT)


def is_set(path):
    return in_scope(path) and path.lower().endswith(SET_EXTENSIONS)


def is_device(path):
    return in_scope(path) and path.lower().endswith(DEVICE_EXTENSION)


def is_dvc(path):
    return in_scope(path) and path.endswith(".dvc")


def staged_paths():
    out = git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z")
    return [p for p in out.decode().split("\0") if p]


def tracked_paths():
    out = git("ls-files", "-z", "--", PROJECT_ROOT)
    return [p for p in out.decode().split("\0") if p]


def leak_names():
    names = set()
    for candidate in (os.environ.get("USER"), os.environ.get("LOGNAME")):
        if candidate:
            names.add(candidate)
    try:
        names.add(getpass.getuser())
    except Exception:
        pass
    for extra in os.environ.get("SET_LEAK_NAMES", "").split(","):
        if extra.strip():
            names.add(extra.strip())
    return sorted(n for n in names if n)


def word_pattern(name):
    return re.compile(
        r"(?<![A-Za-z0-9])" + re.escape(name) + r"(?![A-Za-z0-9])", re.IGNORECASE
    )


TAKE_TOKEN = re.compile(r"<TakeLanes>|</TakeLanes>|<AudioClip ")


def is_template(path):
    """A project that documents a template page, such as GitP/A/Template/LPP-Seq."""
    return "___Template___" in path


def take_lane_clips(text):
    """Line numbers of audio clips inside take lanes."""
    depth, lines = 0, []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for token in TAKE_TOKEN.findall(line):
            if token == "<TakeLanes>":
                depth += 1
            elif token == "</TakeLanes>":
                depth -= 1
            elif depth > 0:
                lines.append(lineno)
    return lines


def check_set(blob, home, name_patterns, template=False):
    """Return a list of (line, message) problems for one Live file blob."""
    if blob.startswith(GZIP_MAGIC):
        return [(0, "blob is gzip; the ableton clean filter did not run "
                    "(run `mise run ableton:filter:install`, then `git add` again)")]
    text = blob.decode("utf-8", errors="replace")
    if not text.lstrip(" \t\r\n").startswith("<?xml"):
        return [(0, "blob is not XML (no <?xml declaration)")]

    problems = []
    home = home.rstrip("/")
    for lineno, line in enumerate(text.splitlines(), start=1):
        if home and home in line:
            problems.append((lineno, "contains $HOME"))
        for match in ATTR_VALUE.finditer(line):
            value = unescape(match.group(1) if match.group(1) is not None else match.group(2),
                             {"&quot;": '"', "&apos;": "'"})
            if home and home in value:
                continue  # already reported for this line
            if any(p.search(value) for p in name_patterns):
                problems.append((lineno, "attribute value contains the username"))
    if template:
        for lineno in take_lane_clips(text):
            problems.append((lineno, "template has a recording hidden in a take lane "
                                     "(run `mise run ableton:template:clean <file>`)"))
    return problems


def check_device(blob, home, name_patterns):
    """Return a list of (line, message) problems for one Max device blob."""
    if not blob.startswith(amxd_filter.MAGIC):
        return [(0, "blob is not the amxd text form; the amxd clean filter did not run "
                    "or could not read the device (run `mise run ableton:filter:install`, "
                    "then `git add` again; an encrypted device can't be stored as text)")]
    problems, manifest = [], []
    try:
        manifest, _ = amxd_filter.split_text(blob)
        amxd_filter.smudge_bytes(blob)
    except amxd_filter.READ_ERRORS as err:
        problems.append((0, "text form does not rebuild a device "
                            f"({type(err).__name__}: {err})"))
    if any(m.get("form") == "frozen" for m in manifest if isinstance(m, dict)):
        problems.append((0, "device is frozen; keep frozen devices in the User Library"))

    text = blob.decode("utf-8", errors="replace")
    home = home.rstrip("/")
    for lineno, line in enumerate(text.splitlines(), start=1):
        if home and home in line:
            problems.append((lineno, "contains $HOME"))
        elif any(p.search(line) for p in name_patterns):
            problems.append((lineno, "contains the username"))
    return problems


def check_dvc(blob):
    if PRIVATE_REMOTE.search(blob.decode("utf-8", errors="replace")):
        return []
    return [(0, ".dvc file does not name `remote: private`")]


def main(argv):
    if len(argv) != 2 or argv[1] not in ("--staged", "--all"):
        sys.stderr.write("usage: check_sets.py --staged | --all\n")
        return 2
    paths = staged_paths() if argv[1] == "--staged" else tracked_paths()
    sets = [p for p in paths if is_set(p)]
    devices = [p for p in paths if is_device(p)]
    dvcs = [p for p in paths if is_dvc(p)]
    home = os.environ.get("HOME", "")
    if home.rstrip("/") in ("", "/"):
        home = ""
    name_patterns = [word_pattern(n) for n in leak_names()]

    failed = 0
    for path in sets + devices + dvcs:
        blob = git("show", ":" + path)
        if path in sets:
            problems = check_set(blob, home, name_patterns, template=is_template(path))
        elif path in devices:
            problems = check_device(blob, home, name_patterns)
        else:
            problems = check_dvc(blob)
        if problems:
            failed += 1
            for lineno, message in problems:
                where = f"{path}:{lineno}" if lineno else path
                print(f"{where}: {message}")
    total = len(sets) + len(devices) + len(dvcs)
    if failed:
        print(f"{failed} of {total} Live project file(s) failed the check", file=sys.stderr)
        return 1
    print(f"{len(sets)} Live file(s), {len(devices)} Max device(s) and {len(dvcs)} .dvc file(s) "
          "passed the check")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
