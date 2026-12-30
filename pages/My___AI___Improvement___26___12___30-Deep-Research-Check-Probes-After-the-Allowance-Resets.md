logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-30 Wed]]
week:: 2026-W53

- ## Situation
	- Workers run [[ChatGPT/Deep-Research]] reports in my signed-in ChatGPT with the `chatgpt-deep-research` skill. Before starting a run, they paste the skill's `scripts/check-run.js` into the ChatGPT tab; it reads ChatGPT's own record of a Deep Research run and says whether the full model ran.
	- When the account's full allowance is used up, ChatGPT runs the lightweight model, `deep-research-mini`, which searches nothing. [[My/AI/Improvement/26/12/29-Deep-Research-Imports-Only-Runs-That-Searched]] added the check so no such run is filed, and told workers to start no run while the check said `lightweight`.
- ## Complication
	- The check judged only the latest completed run. Once a run fell back, every later check read that same run and said `lightweight`, so no worker would ever start a run again, and no one would learn that the allowance had reset. The worker on [codekiln/logseq-encode-garden#1098 Cross-owner agent communication report](https://github.com/codekiln/logseq-encode-garden/pull/1098) found this.
	- The full allowance on my personal account ran out on 2026-12-23 at 13:30 UTC. ChatGPT shows no Deep Research counter or reset date: on 2026-12-30, Settings > Usage showed only the 5-hour and weekly limits it shares with Codex, and the **+** menu shows no count.
- ## Question
	- How can a check that stops runs during an outage also notice when the outage ends, without spending runs to find out?
- ## Answer
	- Off a conversation page, `check-run.js` now reads every Deep Research run of the last 60 days and prints a `next_step`. It dates the allowance's start from the earliest full run in the 30 days before the first lightweight run, and expects the reset 30 days later, per OpenAI's help page. Before that date it says `wait`. After it, it says `probe`: start one run and judge that run's own verdict. A probe that comes back lightweight is not filed, and the next probe waits seven days. A run still in progress counts as the probe, so a second session doesn't start another.
	- The dates also live on [[ChatGPT/Deep-Research/Allowance]], which an agent reads before it opens Chrome, so a session can skip a run without touching ChatGPT. Today it says wait until 2027-01-04 12:30 UTC.
	- This is justified because the earliest full run in that window is the earliest the period can have started, so the reset can't come before the date the check gives. One probe per week after it costs at most a few lightweight runs.
	- Class of mistake: a guard that stops work during an outage keeps reading the evidence from the start of the outage and never tests whether it has ended. Deep Research's spent allowance is the example.
- ## Where it lives
	- [codekiln/logseq-encode-garden#1100 fix(chatgpt-deep-research): wait for the allowance reset, then probe once](https://github.com/codekiln/logseq-encode-garden/pull/1100): rewrites the check, adds the Allowance page and the test, and updates the How-To.
	- `.rulesync/skills/chatgpt-deep-research/scripts/check-run.js` and its `SKILL.md`: the check and when to follow each `next_step`, generated for every harness.
	- [[ChatGPT/Deep-Research/Allowance]]: the recorded dates, the probes, and what ChatGPT's own screens show.
	- [[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]]: step 2 reads the Allowance page and follows `next_step`; Troubleshooting explains the reset estimate.
- ## How it is checked
	- `tests/test_deep_research_check_run_reset.py` runs `check-run.js` in Node against ChatGPT's endpoints replaced by run records shaped like the real ones. It must say `wait` until the reset, `probe` after it, `wait` for seven days after a lightweight probe or while a run is in progress, and `run` after a full probe. `tests/test_deep_research_run_check.py` still shows the footnotes task refusing a lightweight run.
