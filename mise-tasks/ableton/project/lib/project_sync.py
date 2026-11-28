#!/usr/bin/env python3
"""Push, fetch or offload the Samples/ of Live projects under assets/Ableton/Project/.

Usage: project_sync.py push|fetch|offload [<owner> ...]

With no owner, every project with a Samples.dvc is used. Each command names its
.dvc targets and the private remote, since the private bucket's key can't read
the public bucket and a plain `dvc push` would try both.

  push     dvc push -r <remote> <targets>
  fetch    dvc pull -r <remote> <targets>
  offload  delete each project's Samples/ working folder after
           `dvc data status --not-in-remote --granular` shows every file in the
           remote. (`dvc status -c` skips outputs routed to their own remote.)
           The local DVC cache keeps its copy; `fetch` restores the folder.

Environment:
  ABLETON_PROJECT_REMOTE       DVC remote name (default: private)
  ABLETON_PROJECT_FNOX_PROFILE fnox profile holding that remote's B2 key
                               (default: private-assets)
  ABLETON_PROJECT_FNOX_DIR     folder whose fnox.toml defines the profile
                               (default: the repository root)

Exit status: 0 on success, 1 when a check fails, 2 on usage errors.
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from project_add import PROJECT_ROOT, CheckFailed, folder_name  # noqa: E402

COMMANDS = ("push", "fetch", "offload")


def settings(root):
    return (
        os.environ.get("ABLETON_PROJECT_REMOTE", "private"),
        os.environ.get("ABLETON_PROJECT_FNOX_PROFILE", "private-assets"),
        Path(os.environ.get("ABLETON_PROJECT_FNOX_DIR", root)),
    )


def targets(root, owners):
    if owners:
        pointers = [root / PROJECT_ROOT / folder_name(o) / "Samples.dvc" for o in owners]
        missing = [p for p in pointers if not p.exists()]
        if missing:
            raise CheckFailed("no Samples.dvc in " + ", ".join(str(p.parent.relative_to(root)) for p in missing))
    else:
        pointers = sorted((root / PROJECT_ROOT).glob("*/Samples.dvc"))
    for pointer in pointers:
        if "remote: private" not in pointer.read_text():
            raise CheckFailed(f"{pointer.relative_to(root)} does not name `remote: private`")
    return pointers


def dvc(root, args, capture=False):
    remote, profile, fnox_dir = settings(root)
    env = {k: v for k, v in os.environ.items() if not k.startswith("AWS_")}
    # fnox reads fnox.toml from its working folder; dvc runs from the repository.
    chdir = ["sh", "-c", 'cd "$0" && exec "$@"']
    command = [
        *chdir, str(fnox_dir),
        "fnox", "--profile", profile, "--no-defaults", "--no-daemon", "--non-interactive", "exec", "--",
        *chdir, str(root), sys.executable, "-m", "dvc", *map(str, args),
    ]
    print("$ dvc " + " ".join(map(str, args)), flush=True)
    result = subprocess.run(command, env=env, capture_output=capture, text=True)
    if result.returncode != 0:
        if capture:
            sys.stderr.write(result.stdout + result.stderr)
        raise CheckFailed(f"dvc {args[0]} failed")
    return result.stdout


def not_in_remote(root, pointer):
    remote = settings(root)[0]
    samples = pointer.parent / "Samples"
    out = dvc(root, ["data", "status", "--json", "--granular", "--not-in-remote", "-r", remote,
                     samples.relative_to(root)], capture=True)
    data = json.loads(out or "{}")
    return data.get("not_in_remote", [])


def run(root, command, owners):
    pointers = targets(root, owners)
    if not pointers:
        print("no project has a Samples.dvc")
        return
    remote = settings(root)[0]
    rel = [p.relative_to(root) for p in pointers]
    if command == "push":
        dvc(root, ["push", "-r", remote, *rel])
    elif command == "fetch":
        dvc(root, ["pull", "-r", remote, *rel])
    else:
        for pointer in pointers:
            samples = pointer.parent / "Samples"
            if not samples.exists():
                print(f"{samples.relative_to(root)}: already offloaded")
                continue
            missing = not_in_remote(root, pointer)
            if missing:
                listed = ", ".join(missing[:5]) + (f" and {len(missing) - 5} more" if len(missing) > 5 else "")
                raise CheckFailed(f"not in the {remote} remote yet, push first: {listed}")
            shutil.rmtree(samples)
            print(f"{samples.relative_to(root)}: offloaded")


def main(argv):
    if len(argv) < 2 or argv[1] not in COMMANDS:
        sys.stderr.write("usage: project_sync.py push|fetch|offload [<owner> ...]\n")
        return 2
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    try:
        run(root, argv[1], argv[2:])
    except CheckFailed as error:
        print(f"ableton:project:{argv[1]}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
