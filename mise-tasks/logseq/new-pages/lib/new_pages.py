"""List the pages a change adds, for checks that hold only for new pages.

A check that passes edits to existing pages, such as logseq:check-my-pref-audience,
needs to know which pages are new. "New" depends on where the check runs:

- Before a commit, a page is new when HEAD does not have it. In a merge it must
  also be missing from MERGE_HEAD, so merging main does not count the pages main
  added as this branch's own; they were checked when they landed on main.
- With --base REF, as CI runs it on a pull request, a page is new when the merge
  base of REF and HEAD does not have it. That catches a page whose commit skipped
  the hook, such as one rewritten by a rebase or made with --no-verify.

A renamed page counts as new under its new name.

Usage: new_pages.py [--base REF] [PATHSPEC...]
"""

from __future__ import annotations

import subprocess
import sys


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def has(rev: str, path: str) -> bool:
    return subprocess.run(["git", "cat-file", "-e", f"{rev}:{path}"], capture_output=True).returncode == 0


def new_pages(base: str | None = None, pathspecs: list[str] | None = None) -> list[str]:
    spec = ["--", *(pathspecs or [])]
    if base is not None:
        since = git("merge-base", base, "HEAD").strip()
        return git("diff", "--name-only", "--diff-filter=AR", since, "HEAD", *spec).splitlines()
    added = git("diff", "--cached", "--name-only", "--diff-filter=AR", *spec).splitlines()
    if subprocess.run(["git", "rev-parse", "-q", "--verify", "MERGE_HEAD"], capture_output=True).returncode == 0:
        added = [p for p in added if not has("MERGE_HEAD", p)]
    return added


def main(argv: list[str]) -> int:
    base = None
    if argv[:1] == ["--base"]:
        base, argv = argv[1], argv[2:]
    for path in new_pages(base, argv):
        print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
