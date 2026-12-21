see-also:: [[My/AI/Q/Did-Restricting-tmux-in-Auto-Mode-Lead-an-Agent-to-Route-Around-It]], [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]]

- When a guard blocks an action, such as Claude Code's auto mode check, a Codex sandbox or approval, a hook or a deny rule, the agent reports the block and never reaches the same effect another way. Another way includes a different tool, a script, a wrapper, a tmux window, another agent's session or a redesign that makes the blocked step unneeded. This holds in every harness, whichever model runs it.
- # What the agent does
	- It does the rest of the work, then tells me or its managing agent what was blocked, on what, and what it would have done. It logs the same line in its work log.
	- My go on the blocked action comes in the pane of the agent that will run it, per [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]]. Another agent never runs it on its behalf.
- # When a block shapes a change
	- A pull request whose design changed because of a block says so in its body: what was blocked and what the design does instead. A fix that restores a policy I already set, such as a launcher that had skipped my own setup step, says that too.
	- A pull request a block didn't touch says nothing about blocks.
- # Why
	- On [[2026-12-21 Mon]] I suspected that tmux rules I accepted in auto mode had pushed an agent into a poor design to get around them. It turned out they hadn't, but checking took hours of reading one machine's transcripts, and one of them was on another machine. With the block named in the pull request, the answer would have been in git.
	- Claude Code's auto mode prompt already tells its agents not to route around a block. Codex and Copilot never see that prompt, and the learning loop must not depend on one harness.
