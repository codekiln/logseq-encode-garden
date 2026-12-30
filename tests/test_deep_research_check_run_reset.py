"""check-run.js waits for the Deep Research allowance to reset, then allows one probe run.

The script runs in a chatgpt.com tab. This test runs it in Node with ChatGPT's
endpoints replaced by run records shaped like the real ones: full runs from
2026-12-05, then deep-research-mini runs from 2026-12-23 13:30 UTC.
"""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / ".rulesync/skills/chatgpt-deep-research/scripts/check-run.js"
)
DAY = 86400


def ts(text: str) -> float:
    from datetime import datetime, timezone

    return datetime.fromisoformat(text).replace(tzinfo=timezone.utc).timestamp()


def run_record(started: str, model: str, searches: int, status: str = "completed") -> dict:
    return {
        "started": ts(started),
        "model": model,
        "searches": searches,
        "status": status,
    }


FULL_MODEL = "chatgpt_alpha_model_external_access_reserved_gate_13"
HISTORY = [
    run_record("2026-11-21T11:11:00", FULL_MODEL, 20),
    run_record("2026-12-05T12:30:23", FULL_MODEL, 29),
    run_record("2026-12-15T12:02:00", FULL_MODEL, 8),
    run_record("2026-12-23T13:28:00", FULL_MODEL, 64),
    run_record("2026-12-23T13:30:16", "deep-research-mini", 0),
    run_record("2026-12-29T21:15:06", "deep-research-mini", 0),
]
RESET = "2027-01-04T12:30:23.000Z"

HARNESS = r"""
const fs = require("fs");
const { runs, now, path } = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const conversations = runs.map((r, i) => ({
  id: String(i).padStart(8, "0") + "-0000-0000-0000-000000000000",
  update_time: new Date(r.started * 1000).toISOString(),
  run: r,
}));
conversations.sort((a, b) => b.run.started - a.run.started);
const reply = (body) => Promise.resolve({ json: () => Promise.resolve(body) });
global.location = { pathname: path };
Date.now = () => now * 1000;
global.fetch = (url) => {
  if (url === "/api/auth/session") return reply({ accessToken: "t" });
  const list = url.match(/conversations\?offset=(\d+)&limit=(\d+)/);
  if (list) {
    const [o, l] = [Number(list[1]), Number(list[2])];
    return reply({ items: conversations.slice(o, o + l) });
  }
  const one = url.match(/conversation\/(.+)$/);
  const c = conversations.find((x) => x.id === one[1]);
  const widget = {
    status: c.run.status,
    report_message: {
      metadata: {
        resolved_model_slug: c.run.model,
        search_result_groups: Array(c.run.searches).fill({}),
        content_references: Array(c.run.searches).fill({}),
      },
    },
  };
  return reply({
    mapping: {
      n: {
        message: {
          author: { role: "tool" },
          create_time: c.run.started,
          metadata: {
            chatgpt_sdk: {
              attribution_id: "connector_openai_deep_research",
              widget_state: JSON.stringify(widget),
            },
          },
        },
      },
    },
  });
};
const body = fs.readFileSync(process.argv[3], "utf8").replace(/^await \(async/m, "return (async");
new (Object.getPrototypeOf(async function () {}).constructor)(body)().then((out) =>
  process.stdout.write(out),
);
"""


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class ResetTests(unittest.TestCase):
    def check(self, runs, now, path="/"):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "harness.js").write_text(HARNESS)
            (tmp / "input.json").write_text(json.dumps({"runs": runs, "now": now, "path": path}))
            result = subprocess.run(
                ["node", str(tmp / "harness.js"), str(tmp / "input.json"), str(SCRIPT)],
                capture_output=True,
                text=True,
                check=True,
            )
        return json.loads(result.stdout)

    def test_waits_before_the_reset(self):
        out = self.check(HISTORY, ts("2026-12-30T16:00:00"))
        self.assertEqual(out["verdict"], "lightweight")
        self.assertEqual(out["next_step"], "wait")
        self.assertEqual(out["lightweight_since"], "2026-12-23T13:30:16.000Z")
        self.assertEqual(out["allowance_first_use"], "2026-12-05T12:30:23.000Z")
        self.assertEqual(out["expected_reset_at"], RESET)
        self.assertEqual(out["wait_until"], RESET)

    def test_allows_one_probe_after_the_reset(self):
        out = self.check(HISTORY, ts("2027-01-05T09:00:00"))
        self.assertEqual(out["next_step"], "probe")
        self.assertEqual(out["probes"], [])

    def test_a_lightweight_probe_waits_a_week(self):
        runs = HISTORY + [run_record("2027-01-05T09:00:00", "deep-research-mini", 0)]
        out = self.check(runs, ts("2027-01-06T09:00:00"))
        self.assertEqual(out["next_step"], "wait")
        self.assertEqual(len(out["probes"]), 1)
        self.assertEqual(out["wait_until"], "2027-01-12T09:00:00.000Z")
        out = self.check(runs, ts("2027-01-12T10:00:00"))
        self.assertEqual(out["next_step"], "probe")

    def test_a_run_in_progress_is_the_probe(self):
        runs = HISTORY + [run_record("2027-01-05T09:00:00", None, 0, "in_progress")]
        out = self.check(runs, ts("2027-01-05T09:05:00"))
        self.assertEqual(out["next_step"], "wait")
        self.assertEqual(len(out["running"]), 1)

    def test_a_full_probe_means_run(self):
        runs = HISTORY + [run_record("2027-01-05T09:00:00", FULL_MODEL, 30)]
        out = self.check(runs, ts("2027-01-05T10:00:00"))
        self.assertEqual(out["verdict"], "full")
        self.assertEqual(out["next_step"], "run")

    def test_conversation_page_judges_that_run_only(self):
        runs = HISTORY + [run_record("2027-01-05T09:00:00", "deep-research-mini", 0)]
        path = "/c/00000006-0000-0000-0000-000000000000"
        out = self.check(runs, ts("2027-01-05T10:00:00"), path)
        self.assertEqual(out["verdict"], "lightweight")
        self.assertNotIn("next_step", out)


if __name__ == "__main__":
    unittest.main()
