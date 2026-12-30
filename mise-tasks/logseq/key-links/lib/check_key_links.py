"""Check that the keys of every keyboard binding on a garden page link to Key pages.

The rule this enforces is "Binding notation" on [[Logseq/Entity/Key]]:

- A page that shows a binding, such as `*` or `<A-m>`, links each key the binding
  presses to its Key page in parentheses right after it, at least once on the page:
  `*` ([[*]]), `N` ([[⇧]] + [[Key/N]]), `]]` ([[Key/Right-Square-Bracket]] [[Key/Right-Square-Bracket]]).
- Inside the parentheses, `+` joins keys held down together and a space separates
  keys pressed one after another. A comma never appears inside; it only separates
  alternative bindings, each with its own backticks and its own parentheses.
- A key whose Key page has a symbol alias is linked by that symbol, such as [[⇧]] or [[*]].
- A Key link points at a Key page that exists.

Only lines a change adds are checked, so older pages are not forced to migrate.
In a merge, only lines new to both parents count as added; see main().
Bindings are looked for on Keyshort pages and on pages that link a Keyshort or Key
page, but not on Key pages or type pages, which talk about keys rather than show
bindings. Every page and journal is checked for Key links to missing pages.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

KEY_LINK_PREFIX = "Key/"
LINK = re.compile(r"\[\[([^\[\]]+)\]\]")
CODE_SPAN = re.compile(r"(?<!`)`([^`\n]+)`(?!`)")
# The parentheses right after a binding: links and separators only.
GROUP = re.compile(r"\s?\(((?:\s*(?:\+|,)?\s*\[\[[^\[\]]+\]\])+)\s*\)")
GROUP_LINK = re.compile(r"\[\[([^\[\]]+)\]\]")
MODIFIER_WORDS = r"(?:Super|Ctrl|Control|Alt|Shift|Cmd|Command|Option|Meta|Hyper|Win|Fn)"
NEOVIM_NOTATION = re.compile(r"<(?:[ACMSDTacmsdt]-[^>]+|[Ll]eader|[Ll]ocalleader|[Cc][Rr]|[Ee]sc|[Tt]ab|[Ss]pace|[Bb][Ss])>")
MODIFIER_CHAIN = re.compile(rf"^{MODIFIER_WORDS}[+-]\S", re.IGNORECASE)
TMUX_CHAIN = re.compile(r"^[CMS]-\S+$")
FENCE = re.compile(r"^\s*(?:-\s*)?(```|~~~)")


def is_binding(span: str) -> bool:
    """Whether a backticked span reads as a keyboard binding.

    A binding is Neovim notation such as `<A-m>` or `<leader>sw`, a modifier chain
    such as `Super+F` or `M-1`, or a short key sequence: one or two characters, or
    three characters with at least one that is not a letter or digit, such as `3]]`.
    A span that starts with a backslash, slash or colon is a pattern or a command.
    """
    s = span.strip()
    if not s or s != span or " " in s:
        return False
    if s[0] in "\\/:":
        return False
    if NEOVIM_NOTATION.search(s) or MODIFIER_CHAIN.match(s) or TMUX_CHAIN.match(s):
        return True
    if len(s) <= 2:
        return True
    if len(s) == 3 and any(not c.isalnum() for c in s):
        return True
    return False


@dataclass
class KeyPages:
    names: set[str]  # page names such as "Key/N", lowercased
    symbol_of: dict[str, str]  # lowercased Key page name -> its bare symbol alias
    alias_to_name: dict[str, str]  # lowercased alias -> lowercased Key page name

    @classmethod
    def load(cls, pages: Path) -> "KeyPages":
        return cls.from_texts({f.stem.replace("___", "/"): f.read_text(encoding="utf-8") for f in sorted(pages.glob("Key___*.md"))})

    @classmethod
    def from_texts(cls, texts: dict[str, str]) -> "KeyPages":
        """Build from page name -> page text, for Key pages only."""
        names: set[str] = set()
        symbol_of: dict[str, str] = {}
        alias_to_name: dict[str, str] = {}
        for page, text in texts.items():
            frontmatter = text.split("\n- ", 1)[0]
            if "[[Logseq/Entity/Key]]" not in frontmatter:
                continue
            name = page.lower()
            names.add(name)
            for line in frontmatter.splitlines():
                if not line.startswith("alias::"):
                    continue
                for alias in LINK.findall(line):
                    alias_to_name[alias.lower()] = name
                    if not any(c.isalnum() for c in alias):
                        symbol_of.setdefault(name, alias)
        return cls(names, symbol_of, alias_to_name)

    def is_key_link(self, target: str) -> bool:
        t = target.lower()
        return t in self.names or t in self.alias_to_name or t.startswith("key/")


@dataclass
class Problem:
    path: str
    line_no: int
    message: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line_no}: {self.message}"


def in_binding_scope(path: str, text: str) -> bool:
    if not path.startswith("pages/"):
        return False
    if path.startswith("pages/Key___") or "[[Logseq/Entity/Definition]]" in text.split("\n- ", 1)[0]:
        return False  # a Key page or a type page talks about keys, not bindings
    if "___Keyshort___" in path:
        return True
    return bool(re.search(r"\[\[[^\]]*Keyshort[^\]]*\]\]|\[\[Key/", text))


def linked_bindings(text: str, keys: KeyPages) -> set[str]:
    """Bindings that carry a Key link group somewhere on the page."""
    found: set[str] = set()
    for m in CODE_SPAN.finditer(text):
        g = GROUP.match(text, m.end())
        if g and all(keys.is_key_link(t) for t in GROUP_LINK.findall(g.group(1))):
            found.add(m.group(1))
    return found


def check_text(path: str, text: str, added: set[int], keys: KeyPages) -> list[Problem]:
    """Check the added lines (1-based numbers) of one file's new text."""
    problems: list[Problem] = []
    lines = text.splitlines()
    scope = in_binding_scope(path, text)
    linked = linked_bindings(text, keys) if scope else set()
    in_fence = False
    for no, line in enumerate(lines, 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if no not in added or in_fence or line.lstrip().startswith(("alias::", "logseq-entity::")):
            continue
        for target in LINK.findall(line):
            if not target.startswith(KEY_LINK_PREFIX):
                continue
            low = target.lower()
            if low not in keys.names and low not in keys.alias_to_name:
                problems.append(Problem(path, no, f"[[{target}]] links a Key page that does not exist; write the page or leave the key as plain text"))
        if not scope:
            continue
        for m in CODE_SPAN.finditer(line):
            span = m.group(1)
            g = GROUP.match(line, m.end())
            if g:
                if "," in g.group(1):
                    problems.append(Problem(path, no, f"`{span}`: a comma separates alternative bindings, never keys of one binding; join held keys with + and keys pressed in turn with a space"))
                for target in GROUP_LINK.findall(g.group(1)):
                    if target.lower() in keys.symbol_of:
                        problems.append(Problem(path, no, f"`{span}`: [[{target}]] has the symbol alias [[{keys.symbol_of[target.lower()]}]]; link the key by its symbol"))
                continue
            if is_binding(span) and span not in linked:
                problems.append(Problem(path, no, f"`{span}` is a binding with no Key links; add them in parentheses after it at least once on the page, such as `N` ([[⇧]] + [[Key/N]])"))
                linked.add(span)  # report each binding once per page
    return problems


def added_lines(diff: str) -> set[int]:
    """Line numbers in the new file that a `git diff -U0` adds."""
    added: set[int] = set()
    for m in re.finditer(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@", diff, re.MULTILINE):
        start, count = int(m.group(1)), int(m.group(2) or 1)
        added.update(range(start, start + count))
    return added


def main(argv: list[str]) -> int:
    """Check staged files, or with --base REF the files a branch changes since REF.

    Staged: a line counts as added when it is new to HEAD. In a merge it must also
    be new to MERGE_HEAD, so merging main checks only the lines the merge itself
    writes, such as a conflict resolution; main's own lines were checked when they
    landed there. With --base, used by CI on a pull request, a line counts as added
    when it is new since the merge base of REF and HEAD, so a commit that skipped
    the hook, such as one rewritten by a rebase, is still checked before it merges.
    """
    import subprocess

    def git(*args: str) -> str:
        return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout

    def git_ok(*args: str) -> bool:
        return subprocess.run(["git", *args], capture_output=True).returncode == 0

    base = None
    if argv[:1] == ["--base"]:
        base, argv = argv[1], argv[2:]
    root = Path(git("rev-parse", "--show-toplevel").strip())
    if base is not None:
        since = git("merge-base", base, "HEAD").strip()
        changed = git("diff", "--name-only", "--diff-filter=AM", since, "HEAD").splitlines()
        files = argv or changed
        show = lambda f: git("show", f"HEAD:{f}")  # noqa: E731
        diffs = lambda f: [git("diff", "-U0", since, "HEAD", "--", f)]  # noqa: E731
    else:
        changed = git("diff", "--cached", "--name-only", "--diff-filter=AM").splitlines()
        files = argv
        show = lambda f: git("show", f":{f}")  # noqa: E731
        parents = ["HEAD"] + (["MERGE_HEAD"] if git_ok("rev-parse", "-q", "--verify", "MERGE_HEAD") else [])
        diffs = lambda f: [git("diff", "--cached", "-U0", parent, "--", f) for parent in parents]  # noqa: E731
    files = [f for f in files if f.endswith(".md") and (f.startswith("pages/") or f.startswith("journals/"))]
    if not files:
        return 0
    keys = KeyPages.load(root / "pages")
    for f in changed:  # a Key page added in the same change counts as existing
        if f.startswith("pages/Key___") and f.endswith(".md"):
            extra = KeyPages.from_texts({Path(f).stem.replace("___", "/"): show(f)})
            keys.names |= extra.names
            keys.alias_to_name.update(extra.alias_to_name)
            keys.symbol_of.update(extra.symbol_of)
    problems: list[Problem] = []
    for f in files:
        if f not in changed:
            continue
        added = set.intersection(*(added_lines(d) for d in diffs(f)))
        problems += check_text(f, show(f), added, keys)
    for p in problems:
        print(p)
    if problems:
        print("Binding notation: see [[Logseq/Entity/Key]], section Binding notation.")
    return 1 if problems else 0


if __name__ == "__main__":
    import sys

    sys.exit(main(sys.argv[1:]))
