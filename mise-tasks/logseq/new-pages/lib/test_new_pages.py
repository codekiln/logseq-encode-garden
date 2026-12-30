import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from new_pages import new_pages

IDEAS = ["pages/*___Idea___*.md"]


class NewPages(unittest.TestCase):
    """A page main added is not new to a branch that merges main."""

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
        self.write("pages/Start.md", "- start\n")
        self.commit("start")
        self.git("branch", "feature")
        self.write("pages/X___Idea___From-Main.md", "- an idea main added\n")
        self.commit("idea on main")

    def git(self, *args):
        return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout

    def write(self, path, text):
        (self.repo / path).parent.mkdir(parents=True, exist_ok=True)
        (self.repo / path).write_text(text, encoding="utf-8")

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "--no-verify", "-m", message)

    def merge_main_into_feature(self):
        self.git("switch", "-q", "feature")
        self.git("merge", "-q", "--no-commit", "--no-ff", "main")

    def test_staged_page_is_new(self):
        self.write("pages/X___Idea___Mine.md", "- mine\n")
        self.git("add", "-A")
        self.assertEqual(new_pages(None, IDEAS), ["pages/X___Idea___Mine.md"])

    def test_merge_leaves_out_pages_main_added(self):
        self.merge_main_into_feature()
        self.assertEqual(new_pages(None, IDEAS), [])

    def test_merge_keeps_a_page_the_merge_adds(self):
        self.merge_main_into_feature()
        self.write("pages/X___Idea___Mine.md", "- mine\n")
        self.git("add", "-A")
        self.assertEqual(new_pages(None, IDEAS), ["pages/X___Idea___Mine.md"])

    def test_base_lists_pages_added_since_the_merge_base(self):
        self.assertEqual(new_pages("feature", IDEAS), ["pages/X___Idea___From-Main.md"])

    def test_edit_is_not_new(self):
        self.write("pages/Start.md", "- start, edited\n")
        self.git("add", "-A")
        self.assertEqual(new_pages(None, ["pages/*.md"]), [])


if __name__ == "__main__":
    unittest.main()
