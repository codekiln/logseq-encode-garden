see-also:: [[My/AI/Rule/Dev/Workflow/Sub-Agents]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]], [[My/AI/Rule/Store memory where every agent can read it]], [[My/AI/Rule/Suggest-Fixes-That-Reach-Every-Agent]], [[My/AI/Agent/Fleet]]

- When I ask a managing agent to do something, I mean: make sure a worker does it. This holds for an investigation that looks like a few quick commands. A one-command status check, such as reading a pane or a pull request's state, the manager answers itself. A lesson the manager learns goes where every harness reads it, never only in one harness's private memory.
- # On the first turn
	- Send the work to the manager that owns its area, and that manager starts the worker. Dotfiles work goes to `dotfiles-manager`, a garden question to `gardens-manager`. Work in the manager's own area gets a worker in a new window of its own session.
	- Tell me in one line who has it.
- # What the manager keeps
	- It tracks the worker, checks the result against what I asked for, and reports back to me.
	- My go on an action still comes from me in the worker's pane, per [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]].
- # Where a lesson goes
	- A lesson the manager learns goes where every harness, model and machine I use reads it, per [[My/AI/Rule/Suggest-Fixes-That-Reach-Every-Agent]] and [[My/AI/Rule/Store memory where every agent can read it]]. One harness's private memory is at most a backstop beside that.
- [[Example]] [[2026-12-18 Fri]]: I asked my journal manager about a macOS prompt. It traced the prompt itself with `ps` and config searches, then recorded the lesson only in Claude Code's private memory. I told it:
	- > You're the manager. So when I ask you to do something, what I mean is make sure a worker takes care of this.
	- > If you put something in your private memory as your way to address this, then you're not meeting my needs.
