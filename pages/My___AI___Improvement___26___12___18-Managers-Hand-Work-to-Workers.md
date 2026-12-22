logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- When I ask a managing agent for anything beyond a one-command status check, it makes sure a worker does it. On the first turn it sends the work to the manager that owns the area, which starts the worker, and it tracks, checks and reports the result. A lesson it learns goes where every harness reads it.
- ## Why
	- [[Person/codekiln]] in the early afternoon, after my journal manager traced a macOS prompt itself and saved the lesson only in Claude Code's private memory:
		- > You're the manager. So when I ask you to do something, what I mean is make sure a worker takes care of this.
		- > If you put something in your private memory as your way to address this, then you're not meeting my needs.
- ## Where it lives
	- [[My/AI/Rule/Managers-Hand-Work-to-Workers]] holds the rule, linked from [[My/AI/Rule/Dev/Workflow/Sub-Agents]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]], [[My/AI/Rule/Store memory where every agent can read it]] and [[My/AI/Rule/Suggest-Fixes-That-Reach-Every-Agent]].
	- [logseq-encode-garden#768 docs(rule): a managing agent hands codekiln's requests to workers](https://github.com/codekiln/logseq-encode-garden/pull/768) added the rule.
	- [dotfiles#665](https://github.com/codekiln/dotfiles/issues/665) adds a pointer to the rule in the global rules every harness reads.
	- [dotfiles#669 point managers to the hand-work-to-workers rule](https://github.com/codekiln/dotfiles/pull/669) is the pull request that closed the issue above.
- ## How it is checked
	- No mechanical check yet. Nothing lints what a manager does in its own pane, and no check watches `~/.claude/projects/*/memory/` for new files, which would cover only the private-memory half and only in Claude Code.
