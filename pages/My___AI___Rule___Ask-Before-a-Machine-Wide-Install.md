see-also:: [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]], [[mise]], [[Brew]], [[uv]]

- A command that changes every installed tool on my machine needs my go on a Decision page first, per [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]]. One bad run breaks every repository and every agent at once, so the trade-off is mine.
- # Commands that need my go
	- `mise install` or `mise i` with no tool named, with or without `--force`.
	- `mise upgrade` or `mise up` with no tool named, and `mise prune`.
	- `brew upgrade` and `brew cleanup` with no formula named.
	- `uv tool upgrade --all`.
	- Any other command that reinstalls, upgrades or removes every tool a manager holds.
- # Commands that stay yours
	- Installing or upgrading one named tool a task needs, such as `mise install eza` or `brew install jq`.
	- `mise run update` and its steps, driven by the `tend-dotfiles` skill in my dotfiles, which is how the machine gets its updates.
- # How it is checked
	- In [[Claude/Code]] and [[Codex/CLI]], a `PreToolUse` hook from my dotfiles refuses these commands when an agent runs them directly, and its message links this page. It reads only the command line the agent typed, so `mise run update` still runs `mise upgrade` inside its task.
- [[Example]] [[2026-12-18 Fri]]: a worker ran `mise install --force` in a scratch project to re-check one tool. It reinstalled every global tool, left eza and yazi missing, and deadlocked every commit hook on the machine. I wrote: "it weirds me out a little bit that agents are running mise install --force without checking with me."
