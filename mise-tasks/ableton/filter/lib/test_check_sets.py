#!/usr/bin/env python3
"""Tests for check_sets.py (mise run ableton:filter:check). Each test builds a temp git repo with synthetic Sets.

The tests run git and the check with a fake user (HOME=/Users/testuser,
USER=testuser) so they never read or print the real home folder or username.

Run: python3 -m unittest discover -s mise-tasks/ableton/filter/lib
"""

import gzip
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import amxd_filter  # noqa: E402
from test_amxd_filter import encrypted_device, frozen_device, patcher_json, unfrozen_device  # noqa: E402

CHECK = HERE / "check_sets.py"
P = "assets/Ableton/Project/Demo/"

FAKE_HOME = "/Users/testuser"
FAKE_USER = "testuser"

SET_TEMPLATE = """<?xml version="1.0" encoding="UTF-8"?>
<Ableton MajorVersion="5" MinorVersion="11.0_433" Creator="Ableton Live 11.3.13" Revision="">
\t<LiveSet>
\t\t<SampleRef>
\t\t\t<FileRef>
\t\t\t\t<RelativePathType Value="3" />
\t\t\t\t<RelativePath Value="{relative}" />
\t\t\t\t<Path Value="{path}" />
\t\t\t\t<Type Value="1" />
\t\t\t</FileRef>
\t\t</SampleRef>
\t\t<BrowserContentPath Value="{browser}" />
\t</LiveSet>
</Ableton>
"""

CLEAN = dict(
    relative="Samples/Imported/kick.wav",
    path="~/Music/Ableton/Demo Project/Samples/Imported/kick.wav",
    browser="userfolder:~/Music/Ableton/User Library#Samples:kick.wav",
)


def make_set(**overrides):
    return SET_TEMPLATE.format(**{**CLEAN, **overrides}).encode()


def fake_env(extra=None):
    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": FAKE_HOME,
        "USER": FAKE_USER,
        "LOGNAME": FAKE_USER,
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_NAME": "Test",
        "GIT_AUTHOR_EMAIL": "test@example.com",
        "GIT_COMMITTER_NAME": "Test",
        "GIT_COMMITTER_EMAIL": "test@example.com",
        "LANG": "C.UTF-8",
    }
    env.update(extra or {})
    return env


class RepoCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        self.env = fake_env()
        self.git("init", "-q", "-b", "main")

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        return subprocess.run(
            ["git", *args], cwd=self.repo, env=self.env, check=True, capture_output=True
        )

    def stage(self, name, content):
        target = self.repo / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
        self.git("add", name)

    def check(self, mode, extra_env=None):
        env = {**self.env, **(extra_env or {})}
        return subprocess.run(
            [sys.executable, str(CHECK), mode],
            cwd=self.repo, env=env, capture_output=True, text=True,
        )

    def assert_fails(self, result, message):
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(message, result.stdout)
        # The report must not echo the matched name or home folder.
        self.assertNotIn(FAKE_USER, result.stdout + result.stderr)


TAKES = b"""<?xml version="1.0" encoding="UTF-8"?>
<Ableton>
\t<TakeLanes>
\t\t<TakeLanes>
\t\t\t<AudioClip Id="0" Time="0">
\t\t\t</AudioClip>
\t\t</TakeLanes>
\t</TakeLanes>
</Ableton>
"""
T = "assets/Ableton/Project/GitP___A___Template___Demo/"


class TemplateTakes(RepoCase):
    def test_template_with_take_lane_recording_fails(self):
        self.stage(T + "GitP___A___Template___Demo___Set.als", TAKES)
        self.assert_fails(self.check("--staged"), "hidden in a take lane")

    def test_template_with_empty_take_lanes_passes(self):
        self.stage(T + "GitP___A___Template___Demo___Set.als", TAKES.replace(
            b"\t\t\t<AudioClip Id=\"0\" Time=\"0\">\n\t\t\t</AudioClip>\n", b""))
        result = self.check("--staged")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_session_project_may_keep_take_lanes(self):
        self.stage(P + "Demo___Set.als", TAKES)
        result = self.check("--staged")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class StagedMode(RepoCase):
    def test_clean_set_passes(self):
        self.stage(P + "Demo Project/Demo.als", make_set())
        result = self.check("--staged")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("1 Live file(s), 0 Max device(s) and 0 .dvc file(s) passed", result.stdout)

    def test_gzip_blob_from_clone_without_filter_fails(self):
        # A clone with no clean filter stages the gzip file Live wrote.
        self.stage(P + "Demo Project/Demo.als", gzip.compress(make_set()))
        self.assert_fails(self.check("--staged"), "blob is gzip")

    def test_non_xml_blob_fails(self):
        self.stage(P + "Rack.adg", b"not xml at all\n")
        self.assert_fails(self.check("--staged"), "not XML")

    def test_home_in_path_fails(self):
        self.stage(P + "Demo.als", make_set(path=FAKE_HOME + "/Music/Ableton/kick.wav"))
        self.assert_fails(self.check("--staged"), "contains $HOME")

    def test_userfolder_uri_fails(self):
        self.stage(
            P + "Demo.als",
            make_set(browser="userfolder:" + FAKE_HOME + "/Music/Ableton/User Library#x.wav"),
        )
        self.assert_fails(self.check("--staged"), "contains $HOME")

    def test_username_folder_in_relative_path_fails(self):
        # No home folder here: the user named a folder after themselves.
        self.stage(
            P + "Demo.als",
            make_set(relative="../../Samples/" + FAKE_USER + " drums/kick.wav"),
        )
        self.assert_fails(self.check("--staged"), "contains the username")

    def test_username_as_path_segment_fails(self):
        self.stage(P + "Clip.alc", make_set(relative="../" + FAKE_USER + "/kick.wav"))
        self.assert_fails(self.check("--staged"), "contains the username")

    def test_username_inside_a_longer_word_passes(self):
        self.stage(P + "Demo.als", make_set(relative="Samples/" + FAKE_USER + "s/kick.wav"))
        self.assertEqual(self.check("--staged").returncode, 0)

    def test_other_users_home_passes(self):
        # Factory presets carry the home folders of the people at Ableton who saved them.
        self.stage(P + "Preset.adv", make_set(path="/Users/someoneelse/Music/kick.wav"))
        self.assertEqual(self.check("--staged").returncode, 0)

    def test_users_shared_passes(self):
        self.stage(P + "Demo.als", make_set(path="/Users/Shared/Samples/kick.wav"))
        self.assertEqual(self.check("--staged").returncode, 0)

    def test_uppercase_extension_is_checked(self):
        self.stage(P + "DEMO.ALS", gzip.compress(make_set()))
        self.assert_fails(self.check("--staged"), "blob is gzip")

    def test_only_staged_blob_is_read(self):
        # Clean blob staged, gzip file left in the working tree: passes.
        self.stage(P + "Demo.als", make_set())
        (self.repo / P / "Demo.als").write_bytes(gzip.compress(make_set()))
        self.assertEqual(self.check("--staged").returncode, 0)

    def test_non_set_files_are_ignored(self):
        self.stage(P + "notes.txt", ("path " + FAKE_HOME).encode())
        self.assertEqual(self.check("--staged").returncode, 0)

    def test_sets_outside_project_folder_are_ignored(self):
        self.stage("mise-tasks/ableton/Rack.adg", gzip.compress(make_set()))
        self.assertEqual(self.check("--staged").returncode, 0)

    def test_dvc_file_without_private_remote_fails(self):
        self.stage(P + "Samples.dvc", b"outs:\n- path: Samples\n")
        self.assert_fails(self.check("--staged"), "does not name `remote: private`")

    def test_dvc_file_with_private_remote_passes(self):
        self.stage(P + "Samples.dvc", b"outs:\n- md5: abc.dir\n  path: Samples\n  remote: private\n")
        self.assertEqual(self.check("--staged").returncode, 0)


D = P + "Presets/MIDI Effects/Max MIDI Effect/"


def text_form(device):
    return amxd_filter.clean(device)


class Devices(RepoCase):
    def test_unfrozen_text_form_passes(self):
        self.stage(D + "Pad.amxd", text_form(unfrozen_device()))
        result = self.check("--staged")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("0 Live file(s), 1 Max device(s) and 0 .dvc file(s) passed", result.stdout)

    def test_device_stored_as_is_fails(self):
        # A clone without the amxd filter stages the device Live wrote.
        self.stage(D + "Pad.amxd", unfrozen_device())
        self.assert_fails(self.check("--staged"), "not the amxd text form")

    def test_encrypted_device_fails(self):
        # The clean filter stores an encrypted device unchanged.
        self.stage(D + "Pad.amxd", encrypted_device())
        self.assert_fails(self.check("--staged"), "not the amxd text form")

    def test_frozen_device_fails(self):
        self.stage(D + "Pal.amxd", text_form(frozen_device()))
        self.assert_fails(self.check("--staged"), "device is frozen")

    def test_text_form_that_does_not_rebuild_fails(self):
        text = text_form(unfrozen_device()).replace(b'"hex": "6d6d6d6d"', b'"hex": "zz"')
        self.stage(D + "Pad.amxd", text)
        self.assert_fails(self.check("--staged"), "does not rebuild a device")

    def test_home_in_patcher_fails(self):
        patcher = patcher_json(comment=FAKE_HOME + "/Music/kick.wav")
        self.stage(D + "Pad.amxd", text_form(unfrozen_device(patcher=patcher)))
        self.assert_fails(self.check("--staged"), "contains $HOME")

    def test_username_in_patcher_fails(self):
        patcher = patcher_json(comment="built by " + FAKE_USER)
        self.stage(D + "Pad.amxd", text_form(unfrozen_device(patcher=patcher)))
        self.assert_fails(self.check("--staged"), "contains the username")

    def test_uppercase_extension_is_checked(self):
        self.stage(D + "PAD.AMXD", unfrozen_device())
        self.assert_fails(self.check("--staged"), "not the amxd text form")

    def test_devices_outside_project_folder_are_ignored(self):
        self.stage("assets/Launchpad/Pad.amxd", unfrozen_device())
        self.assertEqual(self.check("--staged").returncode, 0)


class AllMode(RepoCase):
    def test_all_clean_sets_pass(self):
        self.stage(P + "a/A.als", make_set())
        self.stage(P + "b/B.adg", make_set())
        self.git("commit", "-q", "-m", "sets")
        result = self.check("--all")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("2 Live file(s), 0 Max device(s) and 0 .dvc file(s) passed", result.stdout)

    def test_one_bad_set_fails_the_run(self):
        self.stage(P + "a/A.als", make_set())
        self.stage(P + "b/B.als", gzip.compress(make_set()))
        self.git("commit", "-q", "-m", "sets")
        result = self.check("--all")
        self.assert_fails(result, P + "b/B.als: blob is gzip")
        self.assertNotIn("a/A.als", result.stdout)

    def test_ci_user_differs_from_the_leaked_user(self):
        # In CI the runner is another user, so only names listed in SET_LEAK_NAMES apply.
        self.stage(P + "A.als", make_set(path=FAKE_HOME + "/Music/kick.wav"))
        self.stage(P + "B.als", make_set(relative="../" + FAKE_USER + " drums/kick.wav"))
        self.git("commit", "-q", "-m", "sets")
        ci = {"HOME": "/home/runner", "USER": "runner", "LOGNAME": "runner"}
        result = self.check("--all", ci)
        self.assertEqual(result.returncode, 0)
        result = self.check("--all", {**ci, "SET_LEAK_NAMES": FAKE_USER})
        self.assertIn(P + "A.als:8: attribute value contains the username", result.stdout)
        self.assertIn(P + "B.als:7: attribute value contains the username", result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
