logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- A manager dismisses a worker with `tmux:dismiss` when it accepts the final report, and `tmux:reap-workers` closes a dismissed worker's window once the agent is idle, wherever it ran, under the same guards for window 0, managers, typed prompts and unsaved Neovim buffers. Idle now means the agent's transcript is unchanged. A dismissed worker also leaves the fleet's state file, so `fleet:restore` never rebuilds it. The class: a finished sign read only from the worker's shape (a worktree, a `ghi-<n>` name) or its screen, when the one who knows it finished, the manager, had no way to say so.
- ## Why
	- 2026-12-22: codekiln noticed that finished workers' windows weren't being closed on the work Mac. A dry run at 07:48 kept every window, most as "not in a worktree, and its name names no work item in a repository".
	- The word "dismiss" has 46 hits across codekiln's repositories and work garden, where "done" has 16211, so a search for it finds only this behavior.
- ## Where it lives
	- [dotfiles#989 tmux:reap-workers keeps finished workers that aren't in a worktree, and reads idle from the screen](https://github.com/codekiln/dotfiles/issues/989), the issue the change fixes.
	- [dotfiles#1025 a manager dismisses a finished worker, and the reaper closes its window](https://github.com/codekiln/dotfiles/pull/1025), the pull request that makes it.
	- The `tmux-ai-lazyvim` and `resolve-dotfiles-issue-with-worker` skills, which tell a manager to dismiss a worker.
	- [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]], which now names the dismissal and transcript idleness.
- ## How it is checked
	- `test/tmux-reap-workers.sh`, run by Lefthook, closes a dismissed worker outside a worktree and one whose worktree is dirty, leaving the worktree; keeps a dismissed one with typed text or unsaved buffers; closes a worker whose screen keeps changing but whose transcript is an hour old and keeps one whose transcript just changed; and checks that `tmux:dismiss` refuses window 0 and managers.
	- `test/fleet-restore.sh` dismisses a worker and checks that neither the fleet's state file, `fleet:record` nor `fleet:restore` names it.
