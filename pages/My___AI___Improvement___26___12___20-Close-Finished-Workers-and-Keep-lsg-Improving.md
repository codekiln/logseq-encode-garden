logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- Every 15 minutes a timer closes each finished worker's tmux window, after removing its worktree without `--force` and deleting its branch only when the pull request merged from that commit. It never closes window 0, a manager, a window where I typed into the prompt, or a Neovim with unsaved changes.
	- Hourly from 07:00 to 23:00, a timer messages gardener-manager to pick the next best logseq-gardener improvement under `priorities.md` when it sits idle with no workers.
- ## Why
	- [[2026-12-20 Sun]], about 08:00: I asked, through encode-manager, that this computer regularly clean up its tmux workers and keep improving logseq-gardener. Finished workers' windows had piled up until I closed them by hand, and an idle gardener-manager waited for me to start its next piece of work.
- ## Where it lives
	- [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] gives the main manager both duties, under "Closing finished workers and keeping lsg improving".
	- [dotfiles#822 Close finished workers' tmux windows and nudge an idle gardener-manager on timers](https://github.com/codekiln/dotfiles/pull/822) adds `tmux:reap-workers`, `lsg:nudge` and their timers, for [dotfiles#820 Timers that reap finished tmux workers and nudge gardener-manager](https://github.com/codekiln/dotfiles/issues/820).
	- [logseq-encode-garden#871 Main manager closes finished workers and keeps lsg improving](https://github.com/codekiln/logseq-encode-garden/pull/871) adds the section to [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] and this page.
- ## How it is checked
	- `test/tmux-reap-workers.sh` and `test/lsg-nudge.sh` in the dotfiles, run by lefthook, start a private tmux server with stub agents and check which windows close, which stay, and when gardener-manager gets the message.
	- `mise run tmux:reap-workers` without `--apply` prints what it would close and why, which the main manager can run at any time.
