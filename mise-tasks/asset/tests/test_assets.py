import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import wave

spec = importlib.util.spec_from_file_location("assets", Path(__file__).parents[1] / "lib/assets.py")
assets = importlib.util.module_from_spec(spec)
spec.loader.exec_module(assets)


class Names(unittest.TestCase):
    def test_roundtrip_spelling(self):
        self.assertEqual(assets.filename("Course Name/Asset/Audio/Lesson/mp3"), "Course-Name___Asset___Audio___Lesson.mp3")

    def test_characters_a_file_name_cannot_hold_are_left_out(self):
        self.assertEqual(assets.filename("Topic/Q/Why X?/Asset/Image/Y/png"), "Topic___Q___Why-X___Asset___Image___Y.png")
        self.assertEqual(assets.filename('Course/Asset/A:Z "B"/mp3'), "Course___Asset___AZ-B.mp3")
        self.assertEqual(assets.filename("Course/Asset/Take #2 at 100%/mp3"), "Course___Asset___Take-2-at-100.mp3")

    def test_ambiguous_names_rejected(self):
        for page in ["Course/Asset/../wav", "Course/Asset/a___b/mp3", "Course//Asset/mp3", "Course/Asset/?/mp3", "Course/Asset/..?/mp3", "Course/Asset/MP3", "Owner/Asset/mp3", "Asset/Owner/Purpose/mp3"]:
            with self.subTest(page=page), self.assertRaises(ValueError):
                assets.filename(page)


class Folder(unittest.TestCase):
    def test_garden_files_sit_in_owning_mount(self):
        self.assertEqual(assets.asset("Course/Asset/Diagram/png"), assets.ROOT / "assets/.remote/logseq-encode-garden/Course___Asset___Diagram.png")

    def test_spaced_pointer_is_found_until_a_hyphenated_one_exists(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(assets, "ROOT", Path(temp)):
            (Path(temp) / "asset-mounts.toml").write_text('[mounts.g]\npath = "assets/.remote/g"\nbucket = "g"\ndvc = "garden"\npublic = "https://example.com/g"\n')
            folder = Path(temp) / "assets/.remote/g"
            folder.mkdir(parents=True)
            page = "Course Name/Asset/Diagram/png"
            self.assertEqual(assets.asset(page), folder / "Course-Name___Asset___Diagram.png")
            (folder / "Course Name___Asset___Diagram.png.dvc").write_text("outs: []\n")
            self.assertEqual(assets.asset(page), folder / "Course Name___Asset___Diagram.png")
            (folder / "Course-Name___Asset___Diagram.png.dvc").write_text("outs: []\n")
            self.assertEqual(assets.asset(page), folder / "Course-Name___Asset___Diagram.png")

    def test_borrowed_mount_alone_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(assets, "ROOT", Path(temp)):
            (Path(temp) / "asset-mounts.toml").write_text('[mounts.g]\npath = "assets/.remote/g"\npublic = "https://example.com/g"\nsource = "github.com/o/g"\n')
            with self.assertRaisesRegex(ValueError, "one mount with a bucket"):
                assets.asset("Course/Asset/Diagram/png")


class Uncompressed(unittest.TestCase):
    def test_add_refuses_uncompressed_audio(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(assets, "dvc") as dvc:
            source = Path(temp) / "lesson.wav"
            source.write_bytes(b"RIFF")
            with patch.object(sys, "argv", ["assets.py", "add", str(source), "Course/Asset/Audio/Lesson/wav"]), self.assertRaisesRegex(ValueError, "uncompressed audio"):
                assets.main()
            dvc.assert_not_called()


class Credentials(unittest.TestCase):
    def test_missing_cache_stops_before_fnox(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(assets, "ROOT", Path(temp)), patch.object(assets.subprocess, "check_output", return_value=str(Path(temp) / ".git")), patch.object(assets.subprocess, "run") as run:
            with self.assertRaisesRegex(ValueError, "encrypted fnox cache"):
                assets.dvc("pull", "example.dvc", remote=True)
            run.assert_not_called()

    def test_incomplete_cache_stops_before_fnox(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(assets, "ROOT", Path(temp)), patch.object(assets.subprocess, "check_output", return_value=str(Path(temp) / ".git")), patch.object(assets.subprocess, "run") as run:
            (Path(temp) / "fnox.local.toml").write_text("[profiles.assets.secrets]\n")
            with self.assertRaisesRegex(ValueError, "missing asset credentials"):
                assets.dvc("pull", "example.dvc", remote=True)
            run.assert_not_called()


class Conversion(unittest.TestCase):
    def test_changed_wav_requires_rebuild(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            helper = root / "mise-tasks/asset/lib/assets.py"
            helper.parent.mkdir(parents=True)
            shutil.copy2(assets.__file__, helper)
            shutil.copy2(Path(assets.__file__).with_name("mounts.py"), helper.with_name("mounts.py"))
            (root / "asset-mounts.toml").write_text('[mounts.g]\npath = "assets/.remote/g"\nbucket = "g"\ndvc = "garden"\n')
            prepare = root / "mise-tasks/gitpa/media/prepare"
            prepare.parent.mkdir(parents=True)
            shutil.copy2(assets.ROOT / "mise-tasks/gitpa/media/prepare", prepare)
            subprocess.run(["git", "init", "-q", temp], check=True)
            subprocess.run([sys.executable, "-m", "dvc", "init", "-q"], cwd=root, check=True)
            (root / ".gitignore").write_text("/assets/.remote/**\n!/assets/.remote/**/\n!/assets/.remote/**/*.dvc\n")
            folder = root / "assets/.remote/g"
            folder.mkdir(parents=True)
            source = folder / "Lesson___Asset___Full.wav"
            def recording(frames):
                with wave.open(str(source), "wb") as wav:
                    wav.setnchannels(1)
                    wav.setsampwidth(2)
                    wav.setframerate(44100)
                    wav.writeframes(b"\x01\x00" * frames)
            recording(44100)
            command = [sys.executable, str(helper), "convert", "Lesson/Asset/Full/wav", "Lesson/Asset/Full/mp3"]
            subprocess.run(command, cwd=root, check=True, capture_output=True)
            output = folder / "Lesson___Asset___Full.mp3"
            original = output.read_bytes()
            recording(88200)
            status = subprocess.check_output([sys.executable, "-m", "dvc", "status"], cwd=root, text=True)
            self.assertIn("changed deps", status)
            subprocess.run(command, cwd=root, check=True, capture_output=True)
            self.assertNotEqual(original, output.read_bytes())
            self.assertIn("up to date", subprocess.check_output([sys.executable, "-m", "dvc", "status"], cwd=root, text=True))
            self.assertIn("stages:", (root / "dvc.lock").read_text())


class Push(unittest.TestCase):
    page = "Course/Asset/Diagram/png"

    def run_main(self, *args):
        calls = []
        with patch.object(assets, "dvc", side_effect=lambda *a, **k: calls.append(("dvc", a, k))), \
                patch.object(assets, "upload_named", side_effect=lambda *a, **k: calls.append(("named", a, k))), \
                patch.object(sys, "argv", ["assets.py", *args]):
            assets.main()
        return calls

    def test_push_uploads_the_named_copy_after_the_dvc_backup(self):
        calls = self.run_main("push", self.page)
        self.assertEqual([c[0] for c in calls], ["dvc", "named"])
        self.assertEqual(calls[0][1][0], "push")
        self.assertEqual(calls[1][1], (self.page, assets.asset(self.page)))
        self.assertEqual(calls[1][2], {"replace": False})

    def test_push_passes_replace_through(self):
        self.assertEqual(self.run_main("push", self.page, "--replace")[1][2], {"replace": True})

    def test_fetch_and_status_upload_nothing(self):
        for action in ("fetch", "status"):
            with self.subTest(action=action):
                self.assertEqual([c[0] for c in self.run_main(action, self.page)], ["dvc"])

    def test_named_upload_uses_the_cached_credentials_and_reports_failure(self):
        seen = []
        fake = type(sys)("cached_credentials")
        fake.run_cached = lambda command, garden: seen.append((command, garden)) or (1 if "--replace" in command else 0)
        with patch.dict(sys.modules, {"cached_credentials": fake}):
            assets.upload_named(self.page, Path("/tmp/x.png"))
            with self.assertRaisesRegex(ValueError, "named copy on B2 was not uploaded"):
                assets.upload_named(self.page, Path("/tmp/x.png"), replace=True)
        command, garden = seen[0]
        self.assertTrue(command[1].endswith("mise-tasks/gitpa/media/lib/b2_upload.py"))
        self.assertEqual(command[2:], ["--garden", str(assets.ROOT), "/tmp/x.png", self.page])
        self.assertEqual(garden, assets.ROOT)
        self.assertEqual(seen[1][0][-1], "--replace")


if __name__ == "__main__":
    unittest.main()
