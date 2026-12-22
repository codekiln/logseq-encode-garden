see-also:: [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]], [[My/AI/Rule/Hand-Me-One-Command-to-Run]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], [[My/Pref/Dev/Tool/SCM/Pull-Request-Title]], [[My/AI/Rule/Fix-the-Class-Not-the-Instance]]

- In every repository, by default, an agent asks for my review, my decision or my go on a pull request only when I can act on it the moment I look: its CI is green, every discussion thread is resolved, it has no merge conflict, and it meets the repository's pull request conventions. Run `check-pr-ready <pr>` from my dotfiles first; when it fails, fix what it prints with the agent that owns the pull request, and bring it to me after that.
- # Ready means all four
	- **CI is green on the current head.** Every check has finished and passed. A check still running isn't green.
	- **Every discussion thread is resolved.** A review comment left open is a question someone is still waiting on.
	- **No merge conflict.** GitHub reports the pull request mergeable, and it isn't a draft. GitHub reports `UNKNOWN` until it has computed the answer; ask again rather than assume.
	- **The repository's conventions are met.** The title says what the change does, per [[My/Pref/Dev/Tool/SCM/Pull-Request-Title]], in words I don't need the diff to understand, plus anything the repository declares, such as a ticket key or a label. A repository declares its own in `.github/pr-ready.json`; a convention that needs code to judge, such as a language review, runs as a required CI check.
- # The same holds for anything else you bring me
	- A command runs as handed: the folder exists, the tools it calls are installed, and nothing it depends on is still waiting to merge.
	- A decision is still open, per [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]].
- # How it is checked
	- `check-pr-ready` in my dotfiles passes a pull request only when all four hold, and prints each one that doesn't. Every harness can run it.
	- `tmux:hand-command` runs it on every `gh pr merge` it is asked to hand me, and opens no pane when it fails.
	- My global agent rule and the skills that bring me commands and decisions tell every agent to run it before naming a pull request to me.
- # Where this came from
	- [[Example]] [[2026-12-22 Tue]]: an agent handed me a merge of two pull requests, one of which conflicted with `main`, under titles I couldn't judge them from. I wrote: "I don't understand why I'm being asked to review these because there are merge conflicts in them. … It goes against my needs to to have my attention directed at something that's not ready for it." Earlier the same day: "The reason I didn't merge these before is because Agents have not dispelled ambiguity for me adequately about what these do. Neither titles are adequately descriptive."
	- [[Example]] [[2026-12-22 Tue]]: the same pull request came to me again with an unresolved review thread. I widened the rule: "across all my repos, by default, don't ask for my review until the ci is green, all discussion threads have been addressed, and the repo's PR conventions have been met."
