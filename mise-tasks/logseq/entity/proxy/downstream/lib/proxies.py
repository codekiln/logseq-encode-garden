"""Shared by the behind and pin tasks beside this folder.

Entity definition: [[Logseq/Entity/Proxy/Downstream]].
How-to: [[Logseq/Entity/Proxy/Downstream/How-To/Follow-a-Page-From-Another-Garden]].

A page follows a page another garden owns when its properties carry `proxy-for`, the
address of the source file on a code forge. `proxy-source-commit` on the same page
names the last commit to that file the page reflects. Git already numbers every
version of the source, so the commit is the version and nobody keeps a number by hand.

The properties are read from YAML frontmatter (`key: value` between `---` lines, as in
Obsidian) or from a Logseq property block (`key:: value` lines at the top of the file).
Only git and the Python standard library are needed.
"""

import os
import re
import shutil
import subprocess
from pathlib import Path
from urllib.parse import unquote

# https://<host>/<owner>/<repo>/blob/<branch>/<path>, or GitLab's /-/blob/ form.
SOURCE = re.compile(r"^https://([^/]+)/(.+?)/(?:-/)?blob/([^/]+)/(.+)$")
KEYS = ("proxy-for", "proxy-source-commit", "proxy-last-sync-date", "proxy-update-guide")
NEEDS_TEND = ("behind", "unpinned", "pin-unknown", "source-missing")
GUIDE = "https://github.com/codekiln/logseq-encode-garden/blob/main/pages/Logseq___Entity___Proxy___Downstream___How-To___Follow-a-Page-From-Another-Garden.md"
LOGSEQ_PROPERTY = re.compile(r"^([A-Za-z0-9_-]+):: ?(.*)$")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


class GardenError(Exception):
    pass


def git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, timeout=300)


def garden_root(start: str | None) -> Path:
    top = git(Path(start or "."), "rev-parse", "--show-toplevel")
    if top.returncode != 0:
        raise GardenError(f"not a git repository: {start or Path.cwd()}")
    return Path(top.stdout.strip())


def _block(lines: list[str]) -> tuple[str, int, int]:
    """Where a page's properties sit: the separator its keys use, and the line range that holds them."""
    if lines and lines[0].strip() == "---":
        for index in range(1, len(lines)):
            if lines[index].strip() == "---":
                return ":", 1, index
        return ":", 1, 1
    end = 0
    while end < len(lines) and LOGSEQ_PROPERTY.match(lines[end]):
        end += 1
    return "::", 0, end


def properties(path: Path) -> dict[str, str]:
    """The proxy keys of a page; empty when it has none."""
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
    except OSError:
        return {}
    separator, start, end = _block(lines)
    found: dict[str, str] = {}
    for line in lines[start:end]:
        key, found_separator, value = line.partition(separator)
        if found_separator and key in KEYS:
            found[key] = value.strip().strip("\"'")
    return found


def _cache_clone(host: str, repo: str, warn) -> Path | None:
    """A clone kept for reading history, made on first use, for machines without ghq."""
    cache = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "garden-proxies" / host / repo
    if (cache / ".git").exists():
        return cache
    cache.parent.mkdir(parents=True, exist_ok=True)
    warn(f"cloning https://{host}/{repo} into {cache} to read its history")
    made = subprocess.run(
        ["git", "clone", "--quiet", "--no-checkout", "--filter=blob:none", f"https://{host}/{repo}.git", str(cache)],
        capture_output=True, text=True, timeout=600,
    )
    if made.returncode != 0:
        warn(f"could not clone https://{host}/{repo}: {made.stderr.strip()}")
        return None
    return cache


def _clone_of(host: str, repo: str, cache: dict[str, Path | None], warn) -> Path | None:
    address = f"{host}/{repo}"
    if address not in cache:
        if shutil.which("ghq"):
            # A machine with ghq keeps its clones there, and cloning a new one is its owner's call.
            out = subprocess.run(["ghq", "list", "--full-path", "--exact", address], capture_output=True, text=True, timeout=60)
            paths = [line for line in out.stdout.splitlines() if line]
            cache[address] = Path(paths[0]) if out.returncode == 0 and len(paths) == 1 else None
        else:
            cache[address] = _cache_clone(host, repo, warn)
    return cache[address]


def _state_of(page: dict, clone: Path) -> None:
    ref, path, pin = f"origin/{page['branch']}", page["source_path"], page["pin"]
    head = git(clone, "log", "-1", "--format=%H", ref, "--", path).stdout.strip()
    page["head"] = head
    if not head or git(clone, "cat-file", "-e", f"{ref}:{path}").returncode != 0:
        page["state"] = "source-missing"
    elif not pin:
        page["state"] = "unpinned"
        # A commit made on the day of the last read counts as after it, so a page is
        # never pinned past a change nobody read.
        day = DATE.search(page["last_sync"])
        since = ["--since", f"{day.group()} 00:00"] if day else []
        page["commits"] = int(git(clone, "rev-list", "--count", *since, ref, "--", path).stdout.strip() or 0)
        if page["commits"] and since:
            page["diff"] = f"git -C '{clone}' log -p --since '{since[1]}' {ref} -- '{path}'"
    elif git(clone, "merge-base", "--is-ancestor", pin, ref).returncode != 0:
        page["state"] = "pin-unknown"
    else:
        page["commits"] = int(git(clone, "rev-list", "--count", f"{pin}..{ref}", "--", path).stdout.strip() or 0)
        page["state"] = "behind" if page["commits"] else "current"
        if page["commits"]:
            page["diff"] = f"git -C '{clone}' diff {pin}..{head} -- '{path}'"


def proxies(garden: Path, fetch: bool = True, warn=lambda text: None) -> list[dict]:
    """Every tracked page of the garden that carries proxy-for, with its state."""
    listed = git(garden, "ls-files", "-z", "--", "*.md")
    if listed.returncode != 0:
        raise GardenError(f"could not list the pages of {garden}: {listed.stderr.strip()}")
    pages, clones, fetched = [], {}, set()
    for name in sorted(filter(None, listed.stdout.split("\0"))):
        keys = properties(garden / name)
        if "proxy-for" not in keys:
            continue
        page = {
            "page": name,
            "source": keys["proxy-for"],
            "pin": keys.get("proxy-source-commit", ""),
            "last_sync": keys.get("proxy-last-sync-date", ""),
            "guide": keys.get("proxy-update-guide", ""),
        }
        pages.append(page)
        match = SOURCE.match(page["source"])
        if not match:
            page["state"] = "not-versioned"
            continue
        host, repo, page["branch"], path = match.groups()
        page["source_path"] = unquote(path)
        page["source_repo"] = f"{host}/{repo}"
        clone = _clone_of(host, repo, clones, warn)
        if clone is None:
            page["state"] = "not-cloned"
            continue
        page["clone"] = str(clone)
        if fetch and (clone, page["branch"]) not in fetched:
            fetched.add((clone, page["branch"]))
            if git(clone, "fetch", "--quiet", "origin", page["branch"]).returncode != 0:
                warn(f"could not fetch {page['source_repo']}; comparing against the clone as it is")
        _state_of(page, clone)
    return pages


def line_for(page: dict) -> str:
    state = page["state"]
    if state == "behind":
        detail = f"{page['commits']} commit(s) to read: {page['diff']}"
    elif state == "unpinned":
        when = f"since {page['last_sync']}" if page["last_sync"] else "in all"
        detail = f"{page['commits']} source commit(s) {when}: {page.get('diff', page['source'])}"
    else:
        detail = page["source"]
    return f"{state}\t{page['page']}\t{detail}"


def set_keys(path: Path, values: dict[str, str]) -> None:
    """Write properties in place: a key the page has keeps its line, a new one follows proxy-for."""
    lines = path.read_text(encoding="utf-8").split("\n")
    separator, start, end = _block(lines)
    left = dict(values)
    for index in range(start, end):
        key = lines[index].partition(separator)[0]
        if key in left:
            lines[index] = f"{key}{separator} {left.pop(key)}"
    anchor = next(index for index in range(start, end) if lines[index].partition(separator)[0] == "proxy-for")
    # A long YAML value may fold onto indented lines; new keys go after them.
    while anchor + 1 < end and lines[anchor + 1][:1] in (" ", "\t"):
        anchor += 1
    lines[anchor + 1 : anchor + 1] = [f"{key}{separator} {value}" for key, value in left.items()]
    path.write_text("\n".join(lines), encoding="utf-8")
