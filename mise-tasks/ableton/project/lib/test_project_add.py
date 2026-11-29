#!/usr/bin/env python3
"""Tests for project_add.py (mise run ableton:project:add).

Each test builds a temp git repo with an owner page and a project folder. The
DVC test runs only where the dvc module imports, such as under
`uv run --python 3.13 --project mise-tasks/asset`.

Run: uv run --python 3.13 --project mise-tasks/asset python -m unittest discover -s mise-tasks/ableton/project/lib
"""

import gzip
import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import project_add  # noqa: E402

OWNER = "GitP/A/Template/Demo Set"
FOLDER = "GitP___A___Template___Demo-Set"
HAS_DVC = importlib.util.find_spec("dvc") is not None

SET = """<?xml version="1.0" encoding="UTF-8"?>
<Ableton MajorVersion="5" Creator="Ableton Live 12.4.16">
\t<LiveSet>
{refs}
\t</LiveSet>
</Ableton>
"""
REF = """\t\t<SampleRef>
\t\t\t<FileRef>
\t\t\t\t<RelativePathType Value="{kind}" />
\t\t\t\t<RelativePath Value="{relative}" />
\t\t\t\t<Path Value="{path}" />
\t\t\t</FileRef>
\t\t</SampleRef>"""


def live_set(*refs, take_lane=()):
    body = "\n".join(REF.format(kind=k, relative=r, path=p) for k, r, p in refs)
    if take_lane:
        lane = "\n".join(REF.format(kind=k, relative=r, path=p) for k, r, p in take_lane)
        body += f"\n\t\t<TakeLanes>\n{lane}\n\t\t</TakeLanes>"
    return gzip.compress(SET.format(refs=body).encode())


PROJECT_SAMPLE = ("3", "Samples/Recorded/take.aif", "~/x/Samples/Recorded/take.aif")
LIBRARY_SAMPLE = ("6", "Samples/kick.wav", "~/Music/Ableton/User Library/Samples/kick.wav")
SET_FOLDER_SAMPLE = ("1", "../../field/rain.wav", "~/Documents/field/rain.wav")
ABSOLUTE_SAMPLE = ("0", "", "/Volumes/Drive/loop.wav")


class ProjectCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        env = {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
        self.env = {**os.environ, **env}
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True, env=self.env)
        (self.root / "pages").mkdir()
        (self.root / "journals").mkdir()
        (self.root / "pages" / "GitP___A___Template___Demo Set.md").write_text("- Demo\n")
        (self.root / ".gitignore").write_text("/assets/Ableton/Project/*/Samples/\n")
        self.project = self.root / "assets" / "Ableton" / "Project" / FOLDER
        self.project.mkdir(parents=True)

    def tearDown(self):
        self.tmp.cleanup()

    def write_set(self, name, *refs, take_lane=()):
        (self.project / name).write_bytes(live_set(*refs, take_lane=take_lane))

    def write_sample(self, relative, data=b"audio"):
        path = self.project / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def staged(self):
        out = subprocess.run(["git", "diff", "--cached", "--name-only"], cwd=self.root,
                             capture_output=True, text=True, check=True, env=self.env).stdout
        return out.split("\n")

    def add(self, owner=OWNER, dry_run=False):
        cwd = os.getcwd()
        os.chdir(self.root)
        try:
            project_add.add(self.root, owner, dry_run=dry_run)
        finally:
            os.chdir(cwd)


class Naming(unittest.TestCase):
    def test_folder_name(self):
        self.assertEqual(project_add.folder_name("GitP/A/Session/26/11/06-Fri"),
                         "GitP___A___Session___26___11___06-Fri")
        self.assertEqual(project_add.folder_name(OWNER), FOLDER)


class Checks(ProjectCase):
    def test_missing_owner_page_fails(self):
        self.write_set(f"{FOLDER}___Set.als")
        with self.assertRaisesRegex(project_add.CheckFailed, "no page"):
            self.add("GitP/A/Template/Other")

    def test_owner_linked_from_a_journal_counts(self):
        (self.root / "pages" / "GitP___A___Template___Demo Set.md").unlink()
        (self.root / "journals" / "2026_11_28.md").write_text(f"- [[{OWNER}]]\n")
        self.write_set(f"{FOLDER}___Set.als", PROJECT_SAMPLE)
        self.add(dry_run=True)

    def test_no_set_fails(self):
        with self.assertRaisesRegex(project_add.CheckFailed, "no Set named"):
            self.add()

    def test_misnamed_set_fails(self):
        self.write_set(f"{FOLDER}___Set.als")
        self.write_set("Untitled.als")
        with self.assertRaisesRegex(project_add.CheckFailed, "rename these Sets.*Untitled.als"):
            self.add()

    def test_set_folder_sample_fails(self):
        self.write_set(f"{FOLDER}___Set.als", PROJECT_SAMPLE, SET_FOLDER_SAMPLE)
        with self.assertRaisesRegex(project_add.CheckFailed, "type 1: rain.wav.*Collect All"):
            self.add()

    def test_absolute_sample_fails(self):
        self.write_set(f"{FOLDER}___Set.als", ABSOLUTE_SAMPLE)
        with self.assertRaisesRegex(project_add.CheckFailed, "type 0: loop.wav"):
            self.add()

    def test_project_and_library_samples_pass(self):
        self.write_set(f"{FOLDER}___Set.als", PROJECT_SAMPLE, LIBRARY_SAMPLE)
        self.write_set(f"{FOLDER}___Set___Alt.als", LIBRARY_SAMPLE)
        self.add()
        staged = self.staged()
        self.assertIn(f"assets/Ableton/Project/{FOLDER}/{FOLDER}___Set.als", staged)
        self.assertIn(f"assets/Ableton/Project/{FOLDER}/{FOLDER}___Set___Alt.als", staged)
        self.assertIn(f"assets/Ableton/Project/{FOLDER}/Ableton Project Info/.gitkeep", staged)

    def test_presets_are_staged_and_backups_are_not(self):
        self.write_set(f"{FOLDER}___Set.als")
        (self.project / "Presets").mkdir()
        (self.project / "Presets" / "Rack.adg").write_bytes(b"x")
        (self.project / "Backup").mkdir()
        (self.project / "Backup" / "Old.adv").write_bytes(b"x")
        self.add()
        staged = self.staged()
        self.assertIn(f"assets/Ableton/Project/{FOLDER}/Presets/Rack.adg", staged)
        self.assertNotIn(f"assets/Ableton/Project/{FOLDER}/Backup/Old.adv", staged)

    def test_dry_run_changes_nothing(self):
        self.write_set(f"{FOLDER}___Set.als")
        self.add(dry_run=True)
        self.assertFalse((self.project / "Ableton Project Info").exists())
        self.assertEqual(self.staged(), [""])

    def test_empty_recordings_are_not_samples(self):
        # Live writes an empty .aif for each armed track when it opens a Set.
        self.write_set(f"{FOLDER}___Set.als")
        (self.project / "Samples" / "Recorded").mkdir(parents=True)
        (self.project / "Samples" / "Recorded" / "Take 0000.aif").write_bytes(b"")
        self.add()
        self.assertFalse((self.project / "Samples.dvc").exists())

    def test_unreferenced_sample_fails(self):
        self.write_set(f"{FOLDER}___Set.als", PROJECT_SAMPLE)
        self.write_sample("Samples/Recorded/take.aif")
        self.write_sample("Samples/Recorded/deleted take.aif")
        with self.assertRaisesRegex(project_add.CheckFailed, r"(?s)1 file.*Samples/Recorded/deleted take.aif"):
            self.add(dry_run=True)

    def test_sample_referenced_by_a_second_set_passes(self):
        self.write_set(f"{FOLDER}___Set.als", PROJECT_SAMPLE)
        self.write_set(f"{FOLDER}___Set___B.als", ("3", "Samples/Recorded/other.aif", ""))
        self.write_sample("Samples/Recorded/take.aif")
        self.write_sample("Samples/Recorded/other.aif")
        self.add(dry_run=True)

    def test_set_folder_reference_into_samples_counts(self):
        self.write_set(f"{FOLDER}___Set.als", PROJECT_SAMPLE)
        self.assertEqual(project_add.sample_uses(gzip.decompress(live_set(
            ("1", "Samples/Recorded/take.aif", ""))).decode()), {"Samples/Recorded/take.aif": {"clip"}})

    def test_take_lane_only_sample_is_listed_and_passes(self):
        self.write_set(f"{FOLDER}___Set.als", PROJECT_SAMPLE,
                       take_lane=[("3", "Samples/Recorded/old take.aif", "")])
        self.write_sample("Samples/Recorded/take.aif")
        self.write_sample("Samples/Recorded/old take.aif")
        from contextlib import redirect_stdout
        import io
        out = io.StringIO()
        with redirect_stdout(out):
            self.add(dry_run=True)
        self.assertIn("1 of 2 file(s) in Samples/ are used only in take lanes", out.getvalue())
        self.assertIn("Samples/Recorded/old take.aif", out.getvalue())

    def test_pointer_without_private_remote_fails(self):
        self.write_set(f"{FOLDER}___Set.als", PROJECT_SAMPLE)
        (self.project / "Samples" / "Recorded").mkdir(parents=True)
        (self.project / "Samples" / "Recorded" / "take.aif").write_bytes(b"audio")
        (self.project / "Samples.dvc").write_text("outs:\n- path: Samples\n")
        with self.assertRaisesRegex(project_add.CheckFailed, "remote: private"):
            self.add()


@unittest.skipUnless(HAS_DVC, "dvc not importable; run under uv with mise-tasks/asset")
class Dvc(ProjectCase):
    def test_samples_go_to_dvc_with_private_remote(self):
        subprocess.run([sys.executable, "-m", "dvc", "init", "-q"], cwd=self.root, check=True)
        (self.root / ".dvcignore").write_text("*.asd\n")
        self.write_set(f"{FOLDER}___Set.als", PROJECT_SAMPLE)
        recorded = self.project / "Samples" / "Recorded"
        recorded.mkdir(parents=True)
        (recorded / "take.aif").write_bytes(os.urandom(2000))
        (recorded / "take.aif.asd").write_bytes(b"analysis")
        self.add()
        pointer = (self.project / "Samples.dvc").read_text()
        self.assertIn("remote: private", pointer)
        self.assertIn("nfiles: 1", pointer)
        self.assertIn(f"assets/Ableton/Project/{FOLDER}/Samples.dvc", self.staged())
        self.assertNotIn(f"assets/Ableton/Project/{FOLDER}/Samples/Recorded/take.aif", self.staged())


if __name__ == "__main__":
    unittest.main(verbosity=2)
