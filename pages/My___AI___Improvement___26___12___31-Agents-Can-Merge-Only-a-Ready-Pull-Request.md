logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- My agents merge their own pull requests in my dotfiles and gardens, with `gh pr merge` in a shell. `check-pr-ready` in my dotfiles says whether a pull request is ready: CI passed, every discussion is addressed, no merge conflict, conventions met. [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]] says to merge only when it prints `READY`.
- ## Complication
	- On [[2026-12-31 Thu]] a worker merged [codekiln/logseq-encode-garden#1122](https://github.com/codekiln/logseq-encode-garden/pull/1122) while `check-pr-ready` printed `NOT READY`: its build check was still pending and GitHub hadn't said whether it merged cleanly. The worker had read the garden as having no CI. Only the worker's reading of the output stood between it and the merge.
- ## Question
	- How does a merge of a pull request that isn't ready stop happening, whichever agent misreads the output?
- ## Answer
	- A hook in Claude Code, Codex, Copilot CLI and Cursor runs `check-pr-ready` itself the moment an agent runs `gh pr merge`, or a `gh api` call that merges, on a pull request in a codekiln or albion-house repository. It refuses the merge unless `check-pr-ready` prints `READY`, and hands the agent the to-do list. A timeout, a hang or an error refuses too, and nothing in the hook lets an agent opt out.
	- The class it fixes: a rule an agent must read correctly before an action it can't take back. Per [[My/AI/Rule/Rules-Start-Dynamic-and-Latch-Static]], the reading becomes a check that runs at the action.
- ## Where it lives
	- [codekiln/dotfiles#1298 · refuse gh pr merge unless check-pr-ready prints READY](https://github.com/codekiln/dotfiles/pull/1298): the hook, its wiring into the four harnesses and its spec, `openspec/specs/pr-merge-guard`.
	- [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]]: its "How it is checked" section names the hook.
- ## How it is checked
	- `test/check-pr-merge.sh` in my dotfiles, a pre-commit hook: with a stub `gh` and `check-pr-ready`, a READY pull request merges; NOT READY, a hang and an error refuse; each way of naming the pull request reaches `check-pr-ready`; someone else's repository passes; and the hook generated for each harness does the same.
