#!/usr/bin/env python3
"""Tests for the ableton clean/smudge filter and `mise run ableton:filter:install`.

Each test builds a temp repo holding a copy of mise-tasks/ableton/filter and the
garden's .gitattributes, and runs git with a fake user (HOME=/Users/testuser) so
the tests never read or print the real home folder or username.

Run: python3 -m unittest discover -s mise-tasks/ableton/filter/lib
"""

import gzip
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILTER_DIR = HERE.parent
REPO_ROOT = FILTER_DIR.parents[2]

FAKE_HOME = "/Users/testuser"
SET_PATH = "assets/Ableton/Project/Demo/Demo___Set.als"

XML = """<?xml version="1.0" encoding="UTF-8"?>
<Ableton MajorVersion="5" Creator="Ableton Live 12.4.16">
\t<LiveSet>
\t\t<FileRef>
\t\t\t<RelativePathType Value="6" />
\t\t\t<RelativePath Value="Samples/kick.wav" />
\t\t\t<Path Value="{home}/Music/Ableton/User Library/Samples/kick.wav" />
\t\t</FileRef>
\t\t<BrowserContentPath Value="userfolder:{home}/Music/Ableton/User Library#Samples:kick.wav" />
\t\t<Tempo Value="{tempo}" />
\t</LiveSet>
</Ableton>
"""


def xml(home="~", tempo="120"):
    return XML.format(home=home, tempo=tempo).encode()


class FilterCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.repo = self.root / "repo"
        self.env = {
            "PATH": os.environ.get("PATH", ""),
            "HOME": FAKE_HOME,
            "USER": "testuser",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_AUTHOR_NAME": "Test",
            "GIT_AUTHOR_EMAIL": "test@example.com",
            "GIT_COMMITTER_NAME": "Test",
            "GIT_COMMITTER_EMAIL": "test@example.com",
            "LANG": "C.UTF-8",
        }
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        dest = self.repo / "mise-tasks" / "ableton" / "filter"
        shutil.copytree(FILTER_DIR, dest, ignore=shutil.ignore_patterns("__pycache__", "test_*"))
        shutil.copy(REPO_ROOT / ".gitattributes", self.repo / ".gitattributes")
        target = self.repo / SET_PATH
        target.parent.mkdir(parents=True)
        target.write_bytes(xml())
        self.git("add", ".")
        self.git("commit", "-q", "-m", "init")

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args, cwd=None):
        return subprocess.run(
            ["git", *args], cwd=cwd or self.repo, env=self.env, check=True, capture_output=True
        ).stdout

    def install(self, *extra_env, cwd=None):
        env = dict(self.env)
        for pair in extra_env:
            env.update(pair)
        return subprocess.run(
            ["bash", "mise-tasks/ableton/filter/install"],
            cwd=cwd or self.repo, env=env, capture_output=True, text=True,
        )

    def working(self):
        return (self.repo / SET_PATH).read_bytes()


class Install(FilterCase):
    def test_check_reports_missing_then_configured(self):
        self.assertEqual(self.install({"usage_check": "true"}).returncode, 1)
        self.assertEqual(self.install().returncode, 0)
        self.assertEqual(self.install({"usage_check": "true"}).returncode, 0)

    def test_install_smudges_working_file_to_gzip_with_home(self):
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("checked out 1 Live file(s)", result.stdout)
        data = self.working()
        self.assertEqual(data[:2], b"\x1f\x8b")
        self.assertEqual(gzip.decompress(data), xml(home=FAKE_HOME))
        self.assertEqual(self.git("status", "--porcelain"), b"")

    def test_install_twice_writes_same_bytes(self):
        self.install()
        first = self.working()
        self.install()
        self.assertEqual(self.working(), first)

    def test_install_leaves_local_changes_alone(self):
        self.install()
        changed = gzip.compress(xml(home=FAKE_HOME, tempo="99"))
        (self.repo / SET_PATH).write_bytes(changed)
        result = self.install()
        self.assertIn("skipped (local changes)", result.stdout)
        self.assertEqual(self.working(), changed)


class RoundTrip(FilterCase):
    def test_live_save_is_stored_as_xml_with_tilde(self):
        self.install()
        (self.repo / SET_PATH).write_bytes(gzip.compress(xml(home=FAKE_HOME, tempo="99")))
        self.git("add", SET_PATH)
        blob = self.git("show", ":" + SET_PATH)
        self.assertEqual(blob, xml(tempo="99"))
        self.assertNotIn(FAKE_HOME.encode(), blob)

    def test_unchanged_save_shows_no_diff(self):
        self.install()
        (self.repo / SET_PATH).write_bytes(gzip.compress(xml(home=FAKE_HOME), mtime=0))
        self.assertEqual(self.git("status", "--porcelain"), b"")

    def test_clone_without_filter_checks_out_plain_xml(self):
        self.install()
        clone = self.root / "clone"
        self.git("clone", "-q", str(self.repo), str(clone), cwd=self.root)
        self.assertEqual((clone / SET_PATH).read_bytes(), xml())

    def test_clone_then_install_smudges(self):
        clone = self.root / "clone"
        self.git("clone", "-q", str(self.repo), str(clone), cwd=self.root)
        result = self.install(cwd=clone)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(gzip.decompress((clone / SET_PATH).read_bytes()), xml(home=FAKE_HOME))

    def test_new_worktree_checks_out_plain_xml_quietly(self):
        # git writes assets/ before mise-tasks/, so smudge falls back to the stored XML.
        self.install()
        tree = self.root / "tree"
        result = subprocess.run(
            ["git", "worktree", "add", "-q", str(tree), "-b", "side"],
            cwd=self.repo, env=self.env, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertEqual((tree / SET_PATH).read_bytes(), xml())
        self.assertEqual(self.git("status", "--porcelain", cwd=tree), b"")

    def test_install_in_worktree_smudges(self):
        self.install()
        tree = self.root / "tree"
        self.git("worktree", "add", "-q", str(tree), "-b", "side")
        result = self.install(cwd=tree)
        self.assertIn("checked out 1 Live file(s)", result.stdout)
        self.assertEqual(gzip.decompress((tree / SET_PATH).read_bytes()), xml(home=FAKE_HOME))


if __name__ == "__main__":
    unittest.main(verbosity=2)
