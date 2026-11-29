#!/usr/bin/env python3
"""Point every Session clip named "silence" at one beat of digital silence.

Usage: silence_clip.py <file.als>

The clip plays `User Library/Samples/Imported/silence.aif`: 26,422 samples of
zero at 48 kHz, mono, 24-bit, which is one beat at the clip's warp markers.
The clip's loop and end markers become 1 beat. The file keeps its format.
"""

import gzip
import re
import sys
from pathlib import Path

RELATIVE = "Samples/Imported/silence.aif"
FRAMES = "26422"
CLIP = re.compile(r"<AudioClip [^>]*>.*?</AudioClip>", re.S)


def fix(clip, home_path, size):
    if '<Name Value="silence" />' not in clip:
        return clip
    for tag in ("CurrentEnd", "LoopEnd", "OutMarker", "HiddenLoopEnd"):
        clip = re.sub(rf'<{tag} Value="[^"]*" />', f'<{tag} Value="1" />', clip)
    clip = re.sub(r'<RelativePathType Value="\d+" />', '<RelativePathType Value="6" />', clip)
    clip = re.sub(r'<RelativePath Value="[^"]*" />', f'<RelativePath Value="{RELATIVE}" />', clip)
    clip = re.sub(r'<Path Value="[^"]*" />', f'<Path Value="{home_path}" />', clip)
    clip = re.sub(r'<OriginalFileSize Value="\d+" />', f'<OriginalFileSize Value="{size}" />', clip)
    clip = re.sub(r'<OriginalCrc Value="\d+" />', '<OriginalCrc Value="0" />', clip)
    clip = re.sub(r'<DefaultDuration Value="\d+" />', f'<DefaultDuration Value="{FRAMES}" />', clip)
    return clip


def main(argv):
    path = Path(argv[1])
    data = path.read_bytes()
    packed = data[:2] == b"\x1f\x8b"
    xml = (gzip.decompress(data) if packed else data).decode("utf-8")
    library = Path.home() / "Music/Ableton/User Library" / RELATIVE
    size = library.stat().st_size
    # A Set stored through the garden's filter writes the home folder as ~.
    home = "~" if '"~/' in xml else str(Path.home())
    home_path = f"{home}/Music/Ableton/User Library/{RELATIVE}"
    count = sum('<Name Value="silence" />' in m.group(0) for m in CLIP.finditer(xml))
    xml = CLIP.sub(lambda m: fix(m.group(0), home_path, size), xml)
    out = xml.encode("utf-8")
    path.write_bytes(gzip.compress(out) if packed else out)
    print(f"{path.name}: {count} silence clip(s) now play {RELATIVE}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
