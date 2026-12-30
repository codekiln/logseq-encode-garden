import contextlib
import io
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from check_key_links import KeyPages, added_lines, check_text, is_binding, main

KEYS = KeyPages.from_texts(
    {
        "Key/N": "logseq-entity:: [[Logseq/Entity/Key]]\n- # N\n",
        "Key/G": "logseq-entity:: [[Logseq/Entity/Key]]\n- # G\n",
        "Key/Shift": "logseq-entity:: [[Logseq/Entity/Key]]\nalias:: [[⇧]], [[Key/Shift (S-)]]\n- # Shift (⇧)\n",
        "Key/Asterisk": "logseq-entity:: [[Logseq/Entity/Key]]\nalias:: [[*]]\n- # Asterisk (*)\n",
        "Key/Right-Square-Bracket": "logseq-entity:: [[Logseq/Entity/Key]]\n- # Right Square Bracket\n",
        "Key/Alt": "logseq-entity:: [[Logseq/Entity/Key]]\nalias:: [[⌥]], [[Key/Option]]\n- # Alt (⌥)\n",
        "Key/M": "logseq-entity:: [[Logseq/Entity/Key]]\n- # M\n",
        "Key/Remapper": "- # Not a Key page\n",
    }
)

Q = "pages/vim___Q___Example.md"
HEAD = "logseq-entity:: [[Logseq/Entity/Question]]\n\n- # Q\n\t- See [[vim/Keyshort/Search]].\n"


def problems(body, path=Q, head=HEAD):
    text = head + body
    first = text.count("\n", 0, len(head)) + 1
    return [p.message for p in check_text(path, text, set(range(first, text.count("\n") + 2)), KEYS)]


class IsBinding(unittest.TestCase):
    def test_bindings(self):
        for s in ["*", "#", "g*", "]]", "n", "N", "3]]", "<a-n>", "<A-m>", "<leader>sw", "Super+F", "M-1", "C-b"]:
            self.assertTrue(is_binding(s), s)

    def test_not_bindings(self):
        for s in ["foo", "get", "ignorecase", ":help star", "/\\<word\\>", "\\<", "git status", "f0b53692"]:
            self.assertFalse(is_binding(s), s)


class CheckText(unittest.TestCase):
    def test_linked_binding_passes(self):
        self.assertEqual(problems("\t- Press `*` ([[*]]) to search.\n"), [])

    def test_chord_and_sequence_pass(self):
        body = "\t- `N` ([[⇧]] + [[Key/N]]) and `]]` ([[Key/Right-Square-Bracket]] [[Key/Right-Square-Bracket]]) and `<A-m>` ([[⌥]] + [[Key/M]])\n"
        self.assertEqual(problems(body), [])

    def test_unlinked_binding_fails(self):
        self.assertEqual(len(problems("\t- Press `*` to search.\n")), 1)

    def test_binding_linked_elsewhere_on_page_passes(self):
        head = HEAD + "\t- First: `*` ([[*]])\n"
        self.assertEqual(problems("\t- Then `*` again.\n", head=head), [])

    def test_same_unlinked_binding_reported_once(self):
        self.assertEqual(len(problems("\t- `n` then `n`\n\t- and `n`\n")), 1)

    def test_comma_inside_group_fails(self):
        msgs = problems("\t- `N` ([[⇧]], [[Key/N]])\n")
        self.assertEqual(len(msgs), 1)
        self.assertIn("comma", msgs[0])

    def test_missing_key_page_fails(self):
        msgs = problems("\t- It is [[⇧]] + [[Key/8]] on a US layout.\n", path="journals/2026_12_28.md", head="- day\n")
        self.assertEqual(len(msgs), 1)
        self.assertIn("does not exist", msgs[0])

    def test_page_without_key_entity_marker_is_not_a_key(self):
        self.assertEqual(len(problems("\t- [[Key/Remapper]]\n", path="journals/x.md", head="- day\n")), 1)

    def test_name_link_with_symbol_alias_fails(self):
        msgs = problems("\t- `*` ([[Key/Asterisk]])\n")
        self.assertEqual(len(msgs), 1)
        self.assertIn("[[*]]", msgs[0])

    def test_name_link_outside_a_binding_passes(self):
        self.assertEqual(problems("\t- Command is [[Key/Asterisk]] here in prose.\n"), [])

    def test_key_and_type_pages_skip_bindings(self):
        self.assertEqual(problems("\t- The character `*`.\n", path="pages/Key___Asterisk.md", head="logseq-entity:: [[Logseq/Entity/Key]]\n- # A\n"), [])
        self.assertEqual(problems("\t- Write `<A-m>` like this.\n", path="pages/Logseq___Entity___Keyshort.md", head="logseq-entity:: [[Logseq/Entity/Definition]]\n- # K\n\t- [[Key/N]]\n"), [])

    def test_alias_by_old_name_counts_as_existing(self):
        msgs = problems("\t- [[Key/Option]]\n", path="journals/x.md", head="- day\n")
        self.assertEqual(msgs, [])

    def test_page_out_of_scope_skips_bindings(self):
        self.assertEqual(problems("\t- run `ls`\n", path="pages/git.md", head="- # git\n"), [])

    def test_unchanged_lines_are_not_checked(self):
        text = HEAD + "\t- Press `*` to search.\n"
        self.assertEqual(check_text(Q, text, set(), KEYS), [])

    def test_code_fence_is_skipped(self):
        self.assertEqual(problems("\t- ~~~\n\t  `*`\n\t  ~~~\n"), [])

    def test_patterns_and_commands_pass(self):
        self.assertEqual(problems("\t- `*` ([[*]]) runs `/\\<word\\>`; see `:help star`, as `foo` finds `Foo`.\n"), [])


class AddedLines(unittest.TestCase):
    def test_hunks(self):
        diff = "@@ -3,0 +4,2 @@\n+a\n+b\n@@ -9 +11 @@\n-x\n+y\n@@ -20,3 +22,0 @@\n"
        self.assertEqual(added_lines(diff), {4, 5, 11})


PAGE = "pages/vim___Keyshort___Example.md"
PAGE_HEAD = "logseq-entity:: [[Logseq/Entity/Keyshort]]\n- # Example\n"


class InRepo(unittest.TestCase):
    """main() in a real repository: a merge and a --base run."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        cwd = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, cwd)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "test@example.com")
        self.git("config", "user.name", "test")
        self.write("pages/Key___N.md", "logseq-entity:: [[Logseq/Entity/Key]]\n- # N\n")
        self.write(PAGE, PAGE_HEAD)
        self.commit("start")
        self.git("branch", "feature")
        # main gains a line with no Key links, as from a commit that skipped the hook
        self.write(PAGE, PAGE_HEAD + "\t- Press `n` to go on.\n")
        self.commit("unlinked binding on main")

    def git(self, *args):
        return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout

    def write(self, path, text):
        (self.repo / path).parent.mkdir(parents=True, exist_ok=True)
        (self.repo / path).write_text(text, encoding="utf-8")

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "--no-verify", "-m", message)

    def run_main(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            code = main(list(args))
        return code, out.getvalue()

    def merge_main_into_feature(self):
        self.git("switch", "-q", "feature")
        self.git("merge", "-q", "--no-commit", "--no-ff", "main")

    def test_merge_skips_lines_main_brought(self):
        self.merge_main_into_feature()
        self.assertEqual(self.run_main(PAGE), (0, ""))

    def test_merge_checks_lines_the_merge_writes(self):
        self.merge_main_into_feature()
        self.write(PAGE, PAGE_HEAD + "\t- Press `n` to go on, or `N` to go back.\n")
        self.git("add", PAGE)
        code, out = self.run_main(PAGE)
        self.assertEqual(code, 1)
        self.assertIn("`n` is a binding with no Key links", out)

    def test_base_checks_every_line_since_the_merge_base(self):
        code, out = self.run_main("--base", "feature")
        self.assertEqual(code, 1)
        self.assertIn("`n` is a binding with no Key links", out)


if __name__ == "__main__":
    unittest.main()
