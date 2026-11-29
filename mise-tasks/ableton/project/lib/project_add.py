#!/usr/bin/env python3
"""Add a Live project folder under assets/Ableton/Project/ to git and DVC.

Usage: project_add.py <owner> [--dry-run]

<owner> is the garden page the project documents, such as
`GitP/A/Template/Pattern A and B`. The project folder is the owner's name with
`___` for each `/` and hyphens for spaces, and each Set in it is named
`<folder>___Set.als` or `<folder>___Set___<Name>.als`.

Steps:
  1. check that the owner page exists and that the folder holds at least one Set
     and no other .als at its top level
  2. refuse a Set with a sample referenced relative to the Set's own folder
     (RelativePathType 1) or only by an absolute path: run Collect All and Save
  3. refuse a file in `Samples/` that no Set references, so only used
     recordings reach the private bucket; list the files a Set references
     only from take lanes, which don't play
  4. write `Ableton Project Info/.gitkeep`, which Live needs to save
  5. if `Samples/` holds files, write a stub `Samples.dvc` naming
     `remote: private` and run `dvc add` on it
  6. stage the Sets, presets, `.gitkeep` and `Samples.dvc`

Exit status: 0 on success, 1 when a check fails, 2 on usage errors.
"""

import gzip
import re
import xml.etree.ElementTree as ET
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path("assets/Ableton/Project")
STUB = "outs:\n- path: Samples\n  remote: private\n"
# Types a Set on another Mac can resolve: 3 Project, 5 Core Library or Pack,
# 6 User Library, 7 built into Live.
PORTABLE_TYPES = {"3", "5", "6", "7"}
SAMPLE_REF = re.compile(r"<SampleRef>(.*?)</SampleRef>", re.S)
FILE_REF = re.compile(r"<FileRef>(.*?)</FileRef>", re.S)
TYPE = re.compile(r'<RelativePathType Value="(\d+)"')
PATH = re.compile(r'<Path Value="([^"]*)"')
RELATIVE = re.compile(r'<RelativePath Value="([^"]*)"')
PRESET_SUFFIXES = (".adg", ".adv", ".alc")


class CheckFailed(Exception):
    pass


def folder_name(owner):
    return owner.strip("/").replace("/", "___").replace(" ", "-")


def owner_page_exists(root, owner):
    stem = owner.strip("/").replace("/", "___")
    if (root / "pages" / f"{stem}.md").exists():
        return True
    link = f"[[{owner.strip('/')}]]"
    for folder in ("pages", "journals"):
        for page in (root / folder).glob("*.md"):
            if link in page.read_text(errors="replace"):
                return True
    return False


def set_files(project, name):
    sets, strays = [], []
    pattern = re.compile(re.escape(name) + r"___Set(___[^/]+)?\.als$", re.I)
    for path in sorted(project.glob("*.als")) + sorted(project.glob("*.ALS")):
        (sets if pattern.match(path.name) else strays).append(path)
    return sorted(set(sets)), sorted(set(strays))


def read_xml(path):
    data = path.read_bytes()
    if data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    return data.decode("utf-8", errors="replace")


def unportable_samples(xml):
    """Return (type, file name) for each sample a Set can't find on another Mac."""
    problems = []
    for sample in SAMPLE_REF.finditer(xml):
        ref = FILE_REF.search(sample.group(1))
        if not ref:
            continue
        body = ref.group(1)
        kind = TYPE.search(body)
        kind = kind.group(1) if kind else "?"
        path = PATH.search(body)
        relative = RELATIVE.search(body)
        target = (path and path.group(1)) or (relative and relative.group(1)) or ""
        if not target or kind in PORTABLE_TYPES:
            continue
        problems.append((kind, target.rsplit("/", 1)[-1]))
    return sorted(set(problems))


def sample_uses(xml):
    """Map each project-relative sample path to where the Set uses it.

    Places are "take lane" for a clip inside a track's TakeLanes and "clip"
    for anything else (Arrangement, Session, Simpler and other devices).
    Only Project (3) and Set-folder (1) references are mapped, since only
    those can point into this project's Samples/.
    """
    uses = {}

    def walk(element, in_take_lane):
        if element.tag == "TakeLanes":
            in_take_lane = True
        if element.tag == "SampleRef":
            kind = element.find("FileRef/RelativePathType")
            relative = element.find("FileRef/RelativePath")
            if kind is not None and relative is not None and kind.get("Value") in ("1", "3"):
                path = relative.get("Value").lstrip("./")
                if path:
                    uses.setdefault(path, set()).add("take lane" if in_take_lane else "clip")
        for child in element:
            walk(child, in_take_lane)

    walk(ET.fromstring(xml), False)
    return uses


def sample_files(project):
    """Files in Samples/ that count as recordings.

    Skips Live's .asd analysis files and the empty .aif Live writes for each
    armed track when it opens a Set.
    """
    samples = project / "Samples"
    if not samples.is_dir():
        return []
    return sorted(p.relative_to(project).as_posix() for p in samples.rglob("*")
                  if p.is_file() and p.suffix.lower() != ".asd" and p.name != ".DS_Store"
                  and p.stat().st_size > 0)


def run(command, root, dry_run):
    print("$ " + " ".join(str(c) for c in command))
    if not dry_run:
        subprocess.run(command, cwd=root, check=True)


def add(root, owner, dry_run=False):
    name = folder_name(owner)
    project = root / PROJECT_ROOT / name
    if not owner_page_exists(root, owner):
        raise CheckFailed(f"no page [[{owner}]] in pages/ or journals/")
    if not project.is_dir():
        raise CheckFailed(f"no project folder {project.relative_to(root)}")
    sets, strays = set_files(project, name)
    if strays:
        names = ", ".join(p.name for p in strays)
        raise CheckFailed(f"rename these Sets to {name}___Set[___<Name>].als: {names}")
    if not sets:
        raise CheckFailed(f"no Set named {name}___Set.als in {project.relative_to(root)}")

    for live_set in sets:
        problems = unportable_samples(read_xml(live_set))
        if problems:
            listed = "; ".join(f"type {kind}: {file}" for kind, file in problems[:10])
            more = f" and {len(problems) - 10} more" if len(problems) > 10 else ""
            raise CheckFailed(
                f"{live_set.name} uses samples outside the project ({listed}{more}). "
                "Open it in Live and run File > Collect All and Save."
            )

    uses = {}
    for live_set in sets:
        for path, places in sample_uses(read_xml(live_set)).items():
            uses.setdefault(path, set()).update(places)
    files = sample_files(project)
    unreferenced = [f for f in files if f not in uses]
    if unreferenced:
        listed = "\n  ".join(unreferenced)
        raise CheckFailed(
            f"{len(unreferenced)} file(s) in Samples/ that no Set references; only used "
            f"recordings go to the private bucket. Delete them, or use them in a Set:\n  {listed}"
        )
    take_lane_only = [f for f in files if uses.get(f) == {"take lane"}]
    if take_lane_only:
        print(f"{len(take_lane_only)} of {len(files)} file(s) in Samples/ are used only "
              "in take lanes, which don't play; they go to the private bucket too:")
        for f in take_lane_only:
            print(f"  {f}")

    stage = [p.relative_to(root) for p in sets]
    keep = project / "Ableton Project Info" / ".gitkeep"
    if not keep.exists():
        print(f"write {keep.relative_to(root)}")
        if not dry_run:
            keep.parent.mkdir(parents=True, exist_ok=True)
            keep.touch()
    stage.append(keep.relative_to(root))

    presets = [p for p in project.rglob("*") if p.suffix.lower() in PRESET_SUFFIXES
               and "Backup" not in p.relative_to(project).parts
               and "Samples" not in p.relative_to(project).parts]
    stage += [p.relative_to(root) for p in sorted(presets)]

    samples = project / "Samples"
    has_samples = samples.is_dir() and any(
        p.is_file() and p.suffix.lower() != ".asd" and p.stat().st_size > 0
        for p in samples.rglob("*")
    )
    pointer = project / "Samples.dvc"
    if has_samples:
        if not pointer.exists():
            print(f"write {pointer.relative_to(root)} (remote: private)")
            if not dry_run:
                pointer.write_text(STUB)
        elif "remote: private" not in pointer.read_text():
            raise CheckFailed(f"{pointer.relative_to(root)} does not name `remote: private`")
        run([sys.executable, "-m", "dvc", "add", samples.relative_to(root)], root, dry_run)
        stage.append(pointer.relative_to(root))
    else:
        print("no samples in Samples/; nothing for DVC")

    run(["git", "add", "--", *stage], root, dry_run)
    print(f"staged {len(sets)} Set(s) for [[{owner}]]")


def main(argv):
    args = [a for a in argv[1:] if a != "--dry-run"]
    if len(args) != 1:
        sys.stderr.write("usage: project_add.py <owner> [--dry-run]\n")
        return 2
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    try:
        add(root, args[0], dry_run="--dry-run" in argv)
    except CheckFailed as error:
        print(f"ableton:project:add: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
