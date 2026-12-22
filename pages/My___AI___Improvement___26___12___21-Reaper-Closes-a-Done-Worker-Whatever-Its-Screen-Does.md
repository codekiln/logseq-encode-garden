logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- `tmux:reap-workers` closes a worker's window 10 minutes after its GitHub issue closed and its last pull request merged, once its worktree is gone and none of its pull requests is open, even if its screen changed. Its idle hash leaves out Claude Code's input box and status lines, and its keep reason says how long the conversation has stayed the same. The class: a sign of being finished read from a screen that can change for reasons unrelated to the work.
- ## Why
	- [dotfiles#956 tmux:reap-workers keeps finished worker windows](https://github.com/codekiln/dotfiles/issues/956), 2026-12-21: eight finished workers in `gardens` stayed open, and closing them by hand freed about 5.5 GB.
- ## Where it lives
	- [dotfiles#960 reap-workers closes a done worker and hashes only the conversation](https://github.com/codekiln/dotfiles/pull/960), for [dotfiles#956](https://github.com/codekiln/dotfiles/issues/956).
	- [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]], which now names the done-worker sign.
- ## How it is checked
	- `test/tmux-reap-workers.sh`, run by Lefthook, closes a done worker whose screen changed. It keeps one in its grace period, one with an open issue, one whose worktree is left and one with an open pull request in its work log, and it checks the idle hash against two real captures of a worker's pane.
