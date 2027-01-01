logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- [[My/AI/Rule/Check-My-Harness-Usage-Yourself]] lists, for each harness, a method that reads my usage without a model request: `/usage` in a temporary [[Claude/Code]] session, `account/rateLimits/read` over `codex app-server` for [[Codex/CLI]], and the usage pages in my regular Chrome for [[CursorAI/CLI]] and [[GitHub/CoPilot/CLI]]. My dotfiles had `usage:report`, a task that prints what each harness has left from a private log of readings.
- ## Complication
	- Nothing filled that log, so on my desktop `usage:report` printed nothing. An agent with a usage question had to run each method by hand, and a launcher choosing a worker's model had no reading to check at all.
- ## Question
	- How does any agent, or a launcher, learn in one step how much of each harness's allowance is left and when it resets?
- ## Answer
	- A timer runs `usage:collect` every quarter hour on Omarchy and macOS. It reads Codex's app server, Claude Code's status line, its limit messages and its `/usage` panel, and records Copilot and Cursor as unknown with the reason. `mise run usage:report` now opens with a table of every pool, marked fresh, stale, exhausted, reset or unknown, and `usage:report --pool-state` tells a launcher whether the pools a new worker would draw on have room.
	- A global skill, `check-harness-usage`, sends a usage question in every harness to the rule page, whose "Where to read it" now starts with `usage:report`.
	- The class of mistake: a method an agent needs exists, but only as steps each agent repeats by hand, so agents skip it or ask me. A program that runs the steps on a timer leaves one command to run.
- ## Where it lives
	- [codekiln/dotfiles#1343 · usage:report shows each harness's live usage and reset, read without a model call](https://github.com/codekiln/dotfiles/pull/1343): the collector, the report, the timer and the skill.
	- [codekiln/dotfiles#712 · show each AI harness's unused capacity and time to reset](https://github.com/codekiln/dotfiles/issues/712): the request.
	- [[My/AI/Rule/Check-My-Harness-Usage-Yourself]]: "Where to read it" starts with `usage:report`.
- ## How it is checked
	- `test/usage-allowance.sh` in the dotfiles runs the collector and the report against a synthetic fixture with fresh, stale, exhausted, reset and unknown pools, and checks the `--pool-state` exit codes. A pre-commit hook runs it whenever the usage tasks change.
