logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-29 Tue]]
week:: 2026-W53

- ## Situation
	- Workers run [[ChatGPT/Deep-Research]] reports for me in my signed-in ChatGPT, through Chrome, with the `chatgpt-deep-research` skill. They follow [[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]], and file each finished report as a garden page. The `chatgpt:deep-research:footnotes` mise task turns the report's citations into footnotes as it imports them.
	- ChatGPT has two Deep Research models: the full one, and a lightweight one called `deep-research-mini`. Once the account's monthly allowance of full runs is used up, ChatGPT switches to the lightweight model without a warning.
- ## Complication
	- From 2026-12-26 to 2026-12-29, ten runs started by workers ended with "Research completed · 0 citations · 0 searches". Their text read like research, and one report contradicted the vendors' own pages. Workers retried, asked for web search in the prompt and started fresh conversations, and every run still came back with 0 searches.
	- The runs' own records in ChatGPT show why. The 14 runs from 2026-12-05 to 2026-12-23 13:27 UTC used the full model, with 8 to 64 search result groups each. Every run from 2026-12-23 13:30 UTC on used `deep-research-mini`, with none. The skill had no step that read which model ran, so each worker found out only after the run had finished.
- ## Question
	- How can an agent tell, before it starts a run and before it files a report, that ChatGPT ran a Deep Research run without searching the web?
- ## Answer
	- Before starting a run, the agent runs the skill's `scripts/check-run.js` in the ChatGPT tab. It reads the model and search count of the account's latest run. When the verdict is `lightweight`, the agent starts no run and tells me the full allowance is used up.
	- The agent runs the check again on the finished conversation and saves its output. The footnotes task now requires that output and stops unless the verdict is `full` with at least one search. A report that searched nothing can't become a garden page.
	- This is justified because a vendor tool that falls back to a weaker mode on its own can return work that looks finished. Reading what the tool recorded about its own run catches the fallback; the look of the output didn't.
	- Class of mistake: an agent accepts a tool's output as the work it asked for without checking the tool's own record of what it did. Deep Research's silent fallback is the example.
- ## Where it lives
	- [codekiln/logseq-encode-garden#1065 fix(chatgpt-deep-research): refuse Deep Research runs that searched nothing](https://github.com/codekiln/logseq-encode-garden/pull/1065): adds the check script, the footnotes task's `--run-check` requirement, and its test.
	- `.rulesync/skills/chatgpt-deep-research/SKILL.md` and `scripts/check-run.js`: the skill every harness loads. It says when to run the check and what each verdict means.
	- [[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]]: the check in steps 2 and 3a, and what to do about the fallback under Troubleshooting.
	- [[ChatGPT/Deep-Research/mise/Task/footnotes]]: the `--run-check` input and the error it raises.
- ## How it is checked
	- `tests/test_deep_research_run_check.py` passes the task a full run and a lightweight run with the field values those runs really recorded. The task must accept the full run, and refuse the lightweight run and any run with 0 searches before it reads the exports.
