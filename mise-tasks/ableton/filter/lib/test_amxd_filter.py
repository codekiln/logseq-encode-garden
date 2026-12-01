#!/usr/bin/env python3
"""Tests for the amxd clean/smudge filter (amxd_filter.py).

The devices are built here from the .amxd layout described in amxd_filter.py:
an unfrozen MIDI Effect whose ptch is patcher JSON and a NUL, a frozen one whose
ptch is an mx@c collective holding text and binary files, and an encrypted one.

The git tests build a temp repo holding a copy of mise-tasks/ableton/filter and
the garden's .gitattributes, and run git with a fake user (HOME=/Users/testuser).

Run: python3 -m unittest discover -s mise-tasks/ableton/filter/lib
"""

import contextlib
import io
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import amxd_filter  # noqa: E402

FILTER_DIR = HERE.parent
REPO_ROOT = FILTER_DIR.parents[2]
FAKE_HOME = "/Users/testuser"
DEVICE_DIR = "assets/Ableton/Project/Demo/Presets/MIDI Effects/Max MIDI Effect/"
DEVICE_PATH = DEVICE_DIR + "Demo Pad.amxd"


# ------------------------------------------------------------- devices ----

def chunk(tag, body):
    return tag + struct.pack("<I", len(body)) + body


def patcher_json(width=200.0, comment="Pad"):
    patcher = {"patcher": {
        "fileversion": 1,
        "devicewidth": width,
        "boxes": [{"box": {"id": "obj-1", "maxclass": "comment", "text": comment}}],
    }}
    return json.dumps(patcher, indent="\t").encode()


def unfrozen_device(patcher=None, meta=True):
    body = (patcher if patcher is not None else patcher_json()) + b"\0"
    head = chunk(b"ampf", b"mmmm") + (chunk(b"meta", b"\0\0\0\0") if meta else b"")
    return head + chunk(b"ptch", body)


def field(tag, data):
    return tag + struct.pack(">I", 8 + len(data)) + data


def frozen_device(files=None, trailer=b""):
    """files: (name, type, content) tuples, stored back to back in an mx@c collective."""
    if files is None:
        files = [
            (b"Demo Pad.amxd", b"JSON", patcher_json() + b"\0"),
            (b"pad.js", b"TEXT", b"outlets = 1;\nfunction bang() { outlet(0, 1); }\n"),
            (b"logo.png", b"PNG ", b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR\xff\xfe"),
        ]
    data, dires, off = b"", b"", 16
    for name, ftype, content in files:
        padded = name + b"\0" * (4 - len(name) % 4)
        fields = (field(b"type", ftype) + field(b"fnam", padded)
                  + field(b"sz32", struct.pack(">I", len(content)))
                  + field(b"of32", struct.pack(">I", off))
                  + field(b"vers", struct.pack(">I", 0))
                  + field(b"flag", struct.pack(">I", 17))
                  + field(b"mdat", struct.pack(">I", 3_847_000_000)))
        dires += b"dire" + struct.pack(">I", 8 + len(fields)) + fields
        data += content
        off += len(content)
    dlst = b"dlst" + struct.pack(">I", 8 + len(dires)) + dires
    ptch = b"mx@c" + struct.pack(">I", 16) + struct.pack(">Q", off) + data + dlst + trailer
    return chunk(b"ampf", b"mmmm") + chunk(b"meta", b"\x07\0\0\0") + chunk(b"ptch", ptch)


def encrypted_device():
    return (chunk(b"ampf", b"aaaa") + chunk(b"meta", b"\0\0\0\0")
            + chunk(b"ciph", b"\x01\0\0\0") + chunk(b"ptch", bytes(range(256)) * 4))


def quiet(fn, data):
    """Run clean or smudge, returning (output, stderr text)."""
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        out = fn(data)
    return out, err.getvalue()


# ----------------------------------------------------------- unit tests ----

class Clean(unittest.TestCase):
    def assert_round_trip(self, device):
        text, err = quiet(amxd_filter.clean, device)
        self.assertEqual(err, "")
        self.assertTrue(text.startswith(amxd_filter.MAGIC))
        self.assertEqual(amxd_filter.smudge(text), device)
        self.assertEqual(amxd_filter.clean(text), text)
        return text

    def test_unfrozen_device_is_text_with_the_patcher_json(self):
        text = self.assert_round_trip(unfrozen_device())
        self.assertNotIn(b"\0", text)
        self.assertIn(b'{"chunk": "ptch", "form": "patcher", "enc": "text", "nul": 1}\n', text)
        self.assertIn(b"@@amxd-entry 1 patcher\n" + patcher_json() + b"\n", text)

    def test_device_without_meta_chunk(self):
        self.assert_round_trip(unfrozen_device(meta=False))

    def test_frozen_device_keeps_binary_files_and_trailer(self):
        text = self.assert_round_trip(frozen_device(trailer=b"stale data"))
        self.assertIn(b'"form": "frozen"', text)
        self.assertIn(b"@@amxd-entry 2 pad.js\noutlets = 1;\n", text)
        manifest, _ = amxd_filter.split_text(text)
        self.assertEqual([m.get("enc") for m in manifest if "entry" in m],
                         ["text", "text", "base64"])

    def test_text_that_looks_like_a_label_goes_in_as_base64(self):
        js = b"// x\n@@amxd-entry 9 fake\n"
        text = self.assert_round_trip(frozen_device(files=[(b"a.js", b"TEXT", js)]))
        self.assertNotIn(b"@@amxd-entry 9 fake", text)

    def test_patcher_that_is_not_utf8_goes_in_as_base64(self):
        text = self.assert_round_trip(unfrozen_device(patcher=b'{"x": "\xff"}'))
        self.assertIn(b'"enc": "base64"', text)

    def test_encrypted_device_is_stored_unchanged_with_a_warning(self):
        device = encrypted_device()
        out, err = quiet(amxd_filter.clean, device)
        self.assertEqual(out, device)
        self.assertIn("stored unchanged (encrypted device)", err)

    def test_truncated_device_is_stored_unchanged(self):
        device = unfrozen_device()[:-10]
        out, err = quiet(amxd_filter.clean, device)
        self.assertEqual(out, device)
        self.assertIn("stored unchanged", err)

    def test_empty_file_is_stored_unchanged(self):
        out, _ = quiet(amxd_filter.clean, b"")
        self.assertEqual(out, b"")


class Smudge(unittest.TestCase):
    def test_device_stored_as_is_passes_through(self):
        device = encrypted_device()
        self.assertEqual(amxd_filter.smudge(device), device)

    def test_edited_patcher_rebuilds_with_new_lengths(self):
        text = amxd_filter.clean(unfrozen_device())
        edited = text.replace(b'"devicewidth": 200.0', b'"devicewidth": 3000.25')
        device = amxd_filter.smudge(edited)
        self.assertEqual(device, unfrozen_device(patcher=patcher_json(width=3000.25)))
        size = int.from_bytes(device[28:32], "little")
        self.assertEqual(len(device), 32 + size)
        json.loads(device[32:].rstrip(b"\0"))

    def test_damaged_text_form_checks_out_unchanged_with_a_warning(self):
        text = amxd_filter.clean(unfrozen_device())
        damaged = text.replace(b'"hex": "6d6d6d6d"', b'"hex": "zz"')
        out, err = quiet(amxd_filter.smudge, damaged)
        self.assertEqual(out, damaged)
        self.assertIn("amxd smudge: checked out the text form unchanged", err)


# ------------------------------------------------------------ git tests ----

class GitCase(unittest.TestCase):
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
        self.git("add", ".")
        self.git("commit", "-q", "-m", "init")
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)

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

    def write(self, data, repo=None, path=DEVICE_PATH):
        target = (repo or self.repo) / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)

    def commit_device(self, data):
        self.write(data)
        self.git("add", DEVICE_PATH)
        self.git("commit", "-q", "-m", "device")


class InstallAmxd(GitCase):
    def test_check_reports_each_filter(self):
        result = self.install({"usage_check": "true"})
        self.assertEqual(result.returncode, 0)
        self.assertIn("ableton filter: configured", result.stdout)
        self.assertIn("amxd filter: configured", result.stdout)
        self.git("config", "--unset", "filter.amxd.smudge")
        result = self.install({"usage_check": "true"})
        self.assertEqual(result.returncode, 1)
        self.assertIn("amxd filter: not configured", result.stdout)

    def test_install_checks_out_devices_through_smudge(self):
        # A clone without the filter holds the text form.
        self.commit_device(unfrozen_device())
        (self.repo / DEVICE_PATH).write_bytes(amxd_filter.clean(unfrozen_device()))
        result = self.install()
        self.assertIn("checked out 1 file(s)", result.stdout)
        self.assertEqual((self.repo / DEVICE_PATH).read_bytes(), unfrozen_device())


class CheckTextDevices(GitCase):
    def test_check_lists_a_device_still_in_text_form(self):
        self.commit_device(unfrozen_device())
        clone = self.root / "clone"
        self.git("clone", "-q", str(self.repo), str(clone), cwd=self.root)
        result = self.install({"usage_check": "true"}, cwd=clone)
        self.assertEqual(result.returncode, 1)
        self.assertIn("still text, which Live can't load: " + DEVICE_PATH, result.stdout)
        self.install(cwd=clone)
        result = self.install({"usage_check": "true"}, cwd=clone)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertNotIn("still text", result.stdout)


class GlobalConfig(GitCase):
    def test_filters_in_the_global_gitconfig_need_a_second_checkout(self):
        # The same lines in ~/.gitconfig reach each checkout's own scripts, but
        # git clone writes assets/ before mise-tasks/, so the first checkout is text.
        self.commit_device(unfrozen_device())
        gitconfig = self.root / "gitconfig"
        env = {**self.env, "GIT_CONFIG_GLOBAL": str(gitconfig)}
        for key in ("filter.ableton.clean", "filter.ableton.smudge",
                    "filter.amxd.clean", "filter.amxd.smudge"):
            value = self.git("config", "--get", key).decode().rstrip("\n")
            subprocess.run(["git", "config", "--global", key, value], env=env, check=True)
        clone = self.root / "clone"
        subprocess.run(["git", "clone", "-q", str(self.repo), str(clone)],
                       env=env, check=True, capture_output=True)
        self.assertTrue((clone / DEVICE_PATH).read_bytes().startswith(amxd_filter.MAGIC))
        (clone / DEVICE_PATH).unlink()
        subprocess.run(["git", "checkout", "--", DEVICE_PATH], cwd=clone, env=env, check=True)
        self.assertEqual((clone / DEVICE_PATH).read_bytes(), unfrozen_device())


class RoundTripAmxd(GitCase):
    def test_device_is_stored_as_text_and_checks_out_identical(self):
        for device in (unfrozen_device(), frozen_device(trailer=b"stale")):
            with self.subTest(frozen=device[32:36] == b"mx@c"):
                self.commit_device(device)
                blob = self.git("show", "HEAD:" + DEVICE_PATH)
                self.assertTrue(blob.startswith(amxd_filter.MAGIC))
                self.assertNotIn(b"\0", blob)
                (self.repo / DEVICE_PATH).unlink()
                self.git("checkout", "--", DEVICE_PATH)
                self.assertEqual((self.repo / DEVICE_PATH).read_bytes(), device)
                self.assertEqual(self.git("status", "--porcelain"), b"")

    def test_crlf_in_the_patcher_survives_core_autocrlf_input(self):
        self.git("config", "core.autocrlf", "input")
        device = unfrozen_device(patcher=b'{\r\n\t"patcher": {}\r\n}')
        self.commit_device(device)
        (self.repo / DEVICE_PATH).unlink()
        self.git("checkout", "--", DEVICE_PATH)
        self.assertEqual((self.repo / DEVICE_PATH).read_bytes(), device)

    def test_encrypted_device_is_stored_as_is(self):
        self.write(encrypted_device())
        self.git("add", DEVICE_PATH)
        self.assertEqual(self.git("show", ":" + DEVICE_PATH), encrypted_device())

    def test_clone_without_filter_holds_the_text_form(self):
        self.commit_device(unfrozen_device())
        clone = self.root / "clone"
        self.git("clone", "-q", str(self.repo), str(clone), cwd=self.root)
        self.assertTrue((clone / DEVICE_PATH).read_bytes().startswith(amxd_filter.MAGIC))

    def test_clone_then_install_smudges(self):
        self.commit_device(unfrozen_device())
        clone = self.root / "clone"
        self.git("clone", "-q", str(self.repo), str(clone), cwd=self.root)
        result = self.install(cwd=clone)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((clone / DEVICE_PATH).read_bytes(), unfrozen_device())

    def test_save_that_changes_the_patcher_shows_one_line_in_the_diff(self):
        self.commit_device(unfrozen_device())
        self.write(unfrozen_device(patcher=patcher_json(comment="Number Pad")))
        diff = self.git("diff", "-U0", "--", DEVICE_PATH).decode()
        changed = [line for line in diff.splitlines()
                   if line[:1] in "+-" and not line.startswith(("+++", "---"))]
        self.assertEqual(len(changed), 2, diff)
        self.assertIn('"text": "Number Pad"', changed[1])

    def test_edit_in_a_worktree_reaches_the_primary_checkout(self):
        self.commit_device(unfrozen_device())
        tree = self.root / "tree"
        self.git("worktree", "add", "-q", str(tree), "-b", "side")
        text = (tree / DEVICE_PATH).read_bytes()
        self.assertTrue(text.startswith(amxd_filter.MAGIC))
        (tree / DEVICE_PATH).write_bytes(text.replace(b'"text": "Pad"', b'"text": "Edited"'))
        self.git("commit", "-q", "-am", "edit", cwd=tree)
        self.git("merge", "-q", "side")
        self.assertEqual((self.repo / DEVICE_PATH).read_bytes(),
                         unfrozen_device(patcher=patcher_json(comment="Edited")))

    def test_new_worktree_checks_out_the_text_form_quietly(self):
        # git writes assets/ before mise-tasks/, so smudge falls back to the stored text.
        self.commit_device(unfrozen_device())
        tree = self.root / "tree"
        result = subprocess.run(
            ["git", "worktree", "add", "-q", str(tree), "-b", "side"],
            cwd=self.repo, env=self.env, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertEqual(self.git("status", "--porcelain", cwd=tree), b"")


class Ignore(unittest.TestCase):
    def test_amxd_devpath_is_ignored(self):
        result = subprocess.run(
            ["git", "check-ignore", "-q", DEVICE_DIR + ".amxd_devpath"],
            cwd=REPO_ROOT, capture_output=True,
        )
        self.assertEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
