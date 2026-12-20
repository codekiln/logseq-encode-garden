#!/usr/bin/env python3
"""List candidate entries for one day's Unfinished Log.

Usage: candidates.py [--date YYYY-MM-DD] [--repo PATH]

--repo is the garden's registered checkout (codekiln's working tree, not an
agent worktree), since codekiln's uncommitted writing lives only there.
Defaults: today, and the main working tree of the current repository.

codekiln's writing is (a) non-merge commits on main's first-parent line authored
that day and (b) for today only, uncommitted and untracked changes under pages/
and journals/. Agent work arrives as pull request merges; those lines are listed
with source "merge" because agents sometimes commit codekiln's text as written.

A link to a page with no file, in codekiln's own lines, is listed as
term-without-page: a term they coined and haven't written up. It may be an
alias or a page that only exists by being linked, so check before keeping it.

Prints one TSV row per candidate, newest first:
time<TAB>source<TAB>file<TAB>line<TAB>signal<TAB>text
The time is the earliest the exact line appears: the author time of the first
commit that added it, or the file's mtime for uncommitted lines. A line's text
changes whenever codekiln edits it, so the earliest time is when it was last
touched, and a later bulk commit of the same text doesn't move it. source is direct (codekiln's own commit),
uncommitted, or merge. A merge row is an agent's pull request; keep it only when
the line is codekiln's own words that the agent committed as written, which the
pull request title or the surrounding text shows. Only lines still present in the working
tree are printed, so finished or deleted spots drop out on their own.
"""
import argparse
import datetime as dt
import os
import re
import subprocess
import sys

AGENT_MARK = re.compile(r"@AI\b|\[\[Ghost Gardener\]\]", re.I)
TRAILING = re.compile(r"(\b(but|and|or|because|so|then|which|that|the|a|to|with)|[,:;\u2014-])\s*$", re.I)
MARKER = re.compile(r"^(TODO|DOING|LATER|NOW)\b\s*(.*)$")
HEADING = re.compile(r"^#{1,6}\s+\S")
LINK = re.compile(r"\[\[([^\]]+)\]\]")
DATE_PAGE = re.compile(r"^\d{4}-\d{2}-\d{2}( \w{3})?$")


def known_pages(repo):
    """Lowercased page names that have a file or are an alias:: of one."""
    names = set()
    pages = os.path.join(repo, "pages")
    for fn in os.listdir(pages):
        if not fn.endswith(".md"):
            continue
        names.add(fn[:-3].replace("___", "/").lower())
        with open(os.path.join(pages, fn), encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if not re.match(r"^[\w-]+::", line):
                    break
                if line.lower().startswith("alias::"):
                    for a in line.split("::", 1)[1].split(","):
                        names.add(a.strip().strip("[]").lower())
    return names


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], check=True, capture_output=True, text=True).stdout


def added_lines(diff_text):
    """Yield (file, text) for each added line in a -U0 diff."""
    path = None
    for line in diff_text.splitlines():
        if line.startswith("+++ "):
            path = line[4:]
            path = path[2:] if path[:2] in ("b/", "w/") else path
            path = None if path == "/dev/null" else path
        elif line.startswith("+") and path:
            yield path, line[1:]


def depth(line):
    return len(line) - len(line.lstrip("\t"))


def signals(lines, i):
    raw = lines[i].rstrip("\n")
    body = raw.lstrip("\t")
    if not body.startswith("- ") and body != "-":
        return None
    text = body[2:].rstrip() if body.startswith("- ") else ""
    if AGENT_MARK.search(text) or "::" in text:
        return None
    nxt = lines[i + 1] if i + 1 < len(lines) else ""
    has_child = nxt.strip() != "" and depth(nxt) > depth(raw)
    if text == "":
        return "empty-bullet"
    m = MARKER.match(text)
    if m:
        if m.group(2).strip() == "":
            return "empty-" + m.group(1).lower()
        if m.group(1) in ("DOING", "NOW") and not has_child:
            return "doing-no-follow-up"
        if m.group(1) in ("TODO", "LATER"):
            return "self-todo"
    if has_child:
        return None
    if HEADING.match(text):
        return "heading-no-body"
    if TRAILING.search(text) and not text.endswith("]]") and not text.endswith(")"):
        return "trails-off"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--repo")
    a = ap.parse_args()
    repo = a.repo or os.path.dirname(git(".", "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    day = dt.date.fromisoformat(a.date)
    nxt = day + dt.timedelta(days=1)

    touched = {}  # (file, text) -> latest time
    log = git(repo, "log", "main", "--first-parent",
              f"--since={day}T00:00", f"--until={nxt}T00:00", "--format=%H %P|%aI")
    for row in log.splitlines():
        shas, when = row.split("|", 1)
        sha, *parents = shas.split()
        when = dt.datetime.fromisoformat(when)
        if when.date() != day or not parents:
            continue
        source = "merge" if len(parents) > 1 else "direct"
        diff = git(repo, "diff", "-U0", "--src-prefix=a/", "--dst-prefix=b/", parents[0], sha, "--", "pages", "journals")
        for key in added_lines(diff):
            touched[key] = min(touched.get(key, (when, source)), (when, source))

    if day == dt.date.today():
        local = dt.datetime.now().astimezone().tzinfo
        files = {}
        for key in added_lines(git(repo, "diff", "-U0", "--src-prefix=a/", "--dst-prefix=b/", "HEAD", "--", "pages", "journals")):
            files.setdefault(key[0], []).append(key[1])
        for f in git(repo, "ls-files", "--others", "--exclude-standard", "--", "pages", "journals").splitlines():
            files[f] = open(os.path.join(repo, f), encoding="utf-8").read().splitlines()
        for f, texts in files.items():
            when = (dt.datetime.fromtimestamp(os.path.getmtime(os.path.join(repo, f)), local), "uncommitted")
            for t in texts:
                touched[(f, t)] = min(touched.get((f, t), when), when)

    known = known_pages(repo)
    rows = []
    by_file = {}
    for (f, t), when in touched.items():
        by_file.setdefault(f, {})[t] = when
    for f, texts in by_file.items():
        p = os.path.join(repo, f)
        if not os.path.exists(p):
            continue
        lines = open(p, encoding="utf-8").read().splitlines()
        for i, line in enumerate(lines):
            if line in texts:
                sig = signals(lines, i)
                if sig:
                    rows.append((texts[line], f, i + 1, sig, line.strip()))
                if texts[line][1] != "merge" and not AGENT_MARK.search(line):
                    for name in LINK.findall(line):
                        if not DATE_PAGE.match(name) and name.lower() not in known:
                            rows.append((texts[line], f, i + 1, "term-without-page", f"[[{name}]]"))
    rows.sort(key=lambda r: r[0][0], reverse=True)
    for (when, source), f, n, sig, text in rows:
        print(f"{when.strftime('%H:%M')}\t{source}\t{f}\t{n}\t{sig}\t{text}")


if __name__ == "__main__":
    sys.exit(main())
