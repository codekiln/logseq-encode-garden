#!/usr/bin/env python3
"""Offline tests for project_sync.py (ableton:project:push, fetch, offload).

The DVC calls are replaced, so these tests need no bucket or key. The commands
were also run against a real B2 bucket on 2026-11-28; see the Live project plan.

Run: python3 -m unittest discover -s mise-tasks/ableton/project/lib
"""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import project_sync  # noqa: E402
from project_add import CheckFailed  # noqa: E402

POINTER = "outs:\n- path: Samples\n  remote: private\n"


class SyncCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.calls = []
        self.missing = []
        project_sync.dvc = lambda root, args, capture=False: self.calls.append(list(map(str, args))) or ""
        project_sync.not_in_remote = lambda root, pointer: self.missing

    def tearDown(self):
        self.tmp.cleanup()

    def project(self, name, pointer=POINTER, samples=True):
        folder = self.root / "assets" / "Ableton" / "Project" / name
        (folder / "Samples" / "Recorded").mkdir(parents=True) if samples else folder.mkdir(parents=True)
        if samples:
            (folder / "Samples" / "Recorded" / "take.aif").write_bytes(b"audio")
        (folder / "Samples.dvc").write_text(pointer)
        return folder


class Sync(SyncCase):
    def test_push_names_targets_and_private_remote(self):
        self.project("A___One")
        self.project("B___Two")
        project_sync.run(self.root, "push", [])
        self.assertEqual(self.calls, [["push", "-r", "private",
                                       "assets/Ableton/Project/A___One/Samples.dvc",
                                       "assets/Ableton/Project/B___Two/Samples.dvc"]])

    def test_fetch_one_owner(self):
        self.project("A___One")
        self.project("B___Two")
        project_sync.run(self.root, "fetch", ["B/Two"])
        self.assertEqual(self.calls, [["pull", "-r", "private", "assets/Ableton/Project/B___Two/Samples.dvc"]])

    def test_pointer_without_private_remote_is_refused(self):
        self.project("A___One", pointer="outs:\n- path: Samples\n")
        with self.assertRaisesRegex(CheckFailed, "remote: private"):
            project_sync.run(self.root, "push", [])
        self.assertEqual(self.calls, [])

    def test_unknown_owner_is_refused(self):
        with self.assertRaisesRegex(CheckFailed, "no Samples.dvc"):
            project_sync.run(self.root, "push", ["Nope/Page"])

    def test_offload_deletes_samples_when_all_in_remote(self):
        folder = self.project("A___One")
        project_sync.run(self.root, "offload", [])
        self.assertFalse((folder / "Samples").exists())
        self.assertTrue((folder / "Samples.dvc").exists())

    def test_offload_refuses_when_a_file_is_missing_from_remote(self):
        folder = self.project("A___One")
        self.missing = ["assets/Ableton/Project/A___One/Samples/Recorded/take.aif"]
        with self.assertRaisesRegex(CheckFailed, "push first"):
            project_sync.run(self.root, "offload", [])
        self.assertTrue((folder / "Samples" / "Recorded" / "take.aif").exists())

    def test_offload_skips_offloaded_project(self):
        self.project("A___One", samples=False)
        project_sync.run(self.root, "offload", [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
