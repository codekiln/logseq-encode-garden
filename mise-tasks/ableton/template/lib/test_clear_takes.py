#!/usr/bin/env python3
"""Tests for clear_takes.py. Run: python3 -m unittest discover -s mise-tasks/ableton/template/lib"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clear_takes  # noqa: E402

REF = '<SampleRef><FileRef><RelativePathType Value="{k}" /><RelativePath Value="{p}" /></FileRef></SampleRef>'
SET = f"""<Ableton>
\t<MainLane>
\t\t<AudioClip Id="1" Time="0">{REF.format(k=6, p="Samples/Recorded/keep.aif")}</AudioClip>
\t</MainLane>
\t<TakeLanes>
\t\t<TakeLanes>
\t\t\t<AudioClip Id="2" Time="0">{REF.format(k=6, p="Samples/Recorded/old.aif")}</AudioClip>
\t\t\t<MidiClip Id="3" Time="0"></MidiClip>
\t\t</TakeLanes>
\t</TakeLanes>
\t<AudioClip Id="4" Time="0">{REF.format(k=5, p="Samples/Core.wav")}</AudioClip>
</Ableton>
"""


class ClearTakes(unittest.TestCase):
    def test_removes_only_take_lane_audio(self):
        cleaned, removed = clear_takes.clear(SET)
        self.assertEqual(removed, 1)
        self.assertNotIn("old.aif", cleaned)
        self.assertIn("keep.aif", cleaned)
        self.assertIn("<MidiClip", cleaned)
        self.assertIn("<TakeLanes>", cleaned)

    def test_recordings_skip_core_library(self):
        self.assertEqual(clear_takes.recordings(SET),
                         {"Samples/Recorded/keep.aif", "Samples/Recorded/old.aif"})

    def test_unbalanced_tags_refuse(self):
        with self.assertRaises(ValueError):
            clear_takes.clear("<TakeLanes><AudioClip Id=\"1\">")


if __name__ == "__main__":
    unittest.main()
