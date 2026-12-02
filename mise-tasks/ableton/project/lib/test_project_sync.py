#!/usr/bin/env python3
"""Offline tests for project_sync.py (ableton:project:push, fetch, offload).

The DVC calls are replaced, so these tests need no bucket or key. The commands
were also run against a real B2 bucket on 2026-11-28; see the Live project plan.

Run: python3 -m unittest discover -s mise-tasks/ableton/project/lib
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import project_sync  # noqa: E402
from project_add import CheckFailed  # noqa: E402

POINTER = "outs:\n- path: Samples\n  remote: private\n"
REAL_DVC = project_sync.dvc  # SyncCase replaces project_sync.dvc
CACHE = """\
[profiles.private-assets.secrets.AWS_ACCESS_KEY_ID.sync]
provider = "sync-age"
value = "encrypted"

[profiles.private-assets.secrets.AWS_SECRET_ACCESS_KEY.sync]
provider = "sync-age"
value = "encrypted"
"""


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


class CachedKey(unittest.TestCase):
    """The B2 key comes from fnox.local.toml in the main checkout, never 1Password."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name).resolve()
        env = {k: v for k, v in os.environ.items() if not k.startswith("ABLETON_PROJECT_")}
        patcher = mock.patch.dict(os.environ, env, clear=True)
        patcher.start()
        self.addCleanup(patcher.stop)

    def tearDown(self):
        self.tmp.cleanup()

    def test_missing_cache_file_is_refused(self):
        with self.assertRaisesRegex(CheckFailed, "fnox.local.toml.*fnox --profile private-assets"):
            project_sync.check_cache(self.dir, "private-assets")

    def test_profile_without_both_keys_is_refused(self):
        (self.dir / "fnox.local.toml").write_text(CACHE.split("\n\n")[0])
        with self.assertRaisesRegex(CheckFailed, "^AWS_SECRET_ACCESS_KEY not cached"):
            project_sync.check_cache(self.dir, "private-assets")

    def test_other_profile_cache_does_not_count(self):
        (self.dir / "fnox.local.toml").write_text(CACHE.replace("private-assets", "assets"))
        with self.assertRaisesRegex(CheckFailed, "AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY not cached"):
            project_sync.check_cache(self.dir, "private-assets")

    def test_cached_profile_passes(self):
        (self.dir / "fnox.local.toml").write_text(CACHE)
        project_sync.check_cache(self.dir, "private-assets")

    def test_worktree_uses_main_checkout(self):
        main, tree = self.dir / "main", self.dir / "tree"
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid"]
        subprocess.run([*git, "init", "-q", str(main)], check=True)
        subprocess.run([*git, "-C", str(main), "commit", "-q", "--allow-empty", "-m", "start"], check=True)
        subprocess.run([*git, "-C", str(main), "worktree", "add", "-q", str(tree)], check=True)
        self.assertEqual(project_sync.fnox_settings(tree)[1], main)
        self.assertEqual(project_sync.fnox_settings(main)[1], main)

    def test_fnox_dir_can_be_set(self):
        os.environ["ABLETON_PROJECT_FNOX_DIR"] = str(self.dir)
        self.assertEqual(project_sync.fnox_settings(Path("/nowhere"))[1], self.dir)

    def test_dvc_runs_fnox_from_cache_folder_and_never_without_cache(self):
        os.environ["ABLETON_PROJECT_FNOX_DIR"] = str(self.dir)
        with mock.patch.object(project_sync.subprocess, "run") as run:
            with self.assertRaises(CheckFailed):
                REAL_DVC(self.dir, ["push"])
            run.assert_not_called()
            (self.dir / "fnox.local.toml").write_text(CACHE)
            run.return_value = subprocess.CompletedProcess([], 0, "", "")
            REAL_DVC(self.dir, ["push"])
        command = run.call_args.args[0]
        fnox = command.index("fnox")
        self.assertEqual(command[fnox - 1], str(self.dir))
        self.assertIn("--if-missing", command[fnox:command.index("exec")])


if __name__ == "__main__":
    unittest.main(verbosity=2)
