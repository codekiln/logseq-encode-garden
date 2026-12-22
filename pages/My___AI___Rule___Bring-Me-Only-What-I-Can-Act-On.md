see-also:: [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]], [[My/AI/Rule/Hand-Me-One-Command-to-Run]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], [[My/AI/Rule/Fix-the-Class-Not-the-Instance]]

- When you point my attention at something to act on, such as a pull request to merge or review, a command to run or a decision to make, it is ready for me now. If I can't act the moment I look, you have spent my attention for nothing, and I learn to trust your next ask less.
- # Ready means
	- A pull request you ask me to merge or review merges cleanly and its checks pass: `gh pr view <n> --json mergeable,mergeStateStatus` shows `MERGEABLE` and `CLEAN`. GitHub reports `UNKNOWN` until it has computed the answer; ask again rather than assume.
	- Its title says what it changes, in words I don't need the diff to understand. "30 broken tests pass again" or "caller pane found again" isn't enough; say what the tests or the task do for me.
	- A command runs as handed: the folder exists, the tools it calls are installed, and nothing it depends on is still waiting to merge.
	- When it isn't ready, get it ready with the agent that owns it, and bring it to me only after that.
- # How it is checked
	- `tmux:hand-command` in my dotfiles refuses a `gh pr merge` whose pull request GitHub doesn't report mergeable and clean.
- # Where this came from
	- [[Example]] [[2026-12-22 Tue]]: an agent handed me a merge of two pull requests, one of which conflicted with `main`, and called them by titles I couldn't judge them from. I wrote: "I don't understand why I'm being asked to review these because there are merge conflicts in them. … It goes against my needs to to have my attention directed at something that's not ready for it." Earlier the same day: "The reason I didn't merge these before is because Agents have not dispelled ambiguity for me adequately about what these do. Neither titles are adequately descriptive."
