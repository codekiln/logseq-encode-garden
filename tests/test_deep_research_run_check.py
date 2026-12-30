"""The Deep Research footnotes task refuses runs that did not search the web."""
import importlib.machinery
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TASK = Path(__file__).resolve().parents[1] / "mise-tasks/chatgpt/deep-research/footnotes"

loader = importlib.machinery.SourceFileLoader("footnotes", str(TASK))
spec = importlib.util.spec_from_loader("footnotes", loader)
footnotes = importlib.util.module_from_spec(spec)
loader.exec_module(footnotes)

FULL = {
    "status": "completed",
    "model": "chatgpt_alpha_model_external_access_reserved_gate_13",
    "search_result_groups": 29,
    "content_references": 67,
    "verdict": "full",
}
LIGHTWEIGHT = {
    "status": "completed",
    "model": "deep-research-mini",
    "search_result_groups": 0,
    "content_references": 0,
    "verdict": "lightweight",
}


class RunCheckTests(unittest.TestCase):
    def test_full_run_passes(self):
        footnotes.require_full_run(FULL)

    def test_lightweight_run_is_refused(self):
        with self.assertRaises(SystemExit) as caught:
            footnotes.require_full_run(LIGHTWEIGHT)
        self.assertIn("deep-research-mini", str(caught.exception))

    def test_zero_searches_is_refused_whatever_the_verdict(self):
        with self.assertRaises(SystemExit):
            footnotes.require_full_run({**FULL, "search_result_groups": 0})

    def test_task_stops_before_reading_exports(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            check = tmp / "run-check.json"
            check.write_text(json.dumps(LIGHTWEIGHT))
            result = subprocess.run(
                [
                    sys.executable,
                    str(TASK),
                    "--pdf",
                    str(tmp / "missing.pdf"),
                    "--markdown",
                    str(tmp / "missing.md"),
                    "--run-check",
                    str(check),
                ],
                capture_output=True,
                text=True,
            )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("did not search the web", result.stderr)


if __name__ == "__main__":
    unittest.main()
