logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- `tmux:ai-lazyvim --issue 713 --slug snowflake-cli` names the window, the agent session, the branch and the worktree `ghi-713-snowflake-cli`, and refuses a hand-built name; `tmux:check-managers` reports, and exits 1 on, a window 0 without its LazyVim and any agent window with a wrong name. The class: names each agent builds by hand, so the same work goes by several names.
- ## Why
	- [dotfiles#718 tmux:ai-lazyvim should derive the worker's name](https://github.com/codekiln/dotfiles/issues/718), 2026-12-19: a long-running manager named a window `GI-713 snowflake-cli` and its branch something else, following its own stale copy of the worker skill.
- ## Where it lives
	- [logseq-encode-garden#734 name development assets <id>-<slug> across tools](https://github.com/codekiln/logseq-encode-garden/pull/734) adds [[My/Pref/Dev/Naming/Development-Asset]] and [[My/AI/Rule/Tmux/Window/Name-After-the-Work-Item]].
	- [dotfiles#738 derive worker names and worktrees in tmux:ai-lazyvim](https://github.com/codekiln/dotfiles/pull/738), for [dotfiles#718](https://github.com/codekiln/dotfiles/issues/718) and [dotfiles#723](https://github.com/codekiln/dotfiles/issues/723).
	- [dotfiles#749 check window 0's LazyVim and every agent window's names in tmux:check-managers](https://github.com/codekiln/dotfiles/pull/749), for [dotfiles#727](https://github.com/codekiln/dotfiles/issues/727).
- ## How it is checked
	- `test/tmux-ai-lazyvim-derive-name.sh` and `test/tmux-check-managers-fleet.sh`, run by Lefthook; `tmux:check-managers` itself checks the live fleet.
