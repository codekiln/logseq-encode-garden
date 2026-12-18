logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- A Neovim that `tmux:ai-lazyvim` opens beside an agent no longer starts [[Marksman]]; `:MarksmanOn` turns it on there. The Neovim I read keeps Marksman, and after a crash Marksman restarts once, quietly, instead of showing a "quit with exit code" warning each time.
	- A manager passes `--marksman` to `tmux:ai-lazyvim` for the window I read, so that Neovim keeps Marksman even when it is started or reused by an agent.
- ## Why
	- I found the "Marksman quit" notifications really distracting (08:50 ET, relayed by my journal manager). With about 13 Neovims open on one large garden, each Marksman used about 300 MB and timed out at startup under the load.
	- The first fix turned Marksman off in the Neovim I read too, so the flag followed.
- ## Where it lives
	- [dotfiles#613 restart Marksman once after a crash, off in agent Neovims](https://github.com/codekiln/dotfiles/pull/613) carries the restart, the `NVIM_MARKSMAN=off` default for agent Neovims and `:MarksmanOn`.
	- [dotfiles#616 ai-lazyvim --marksman runs Marksman in the Neovim codekiln reads](https://github.com/codekiln/dotfiles/pull/616) adds the flag and tells managers in the `tmux-ai-lazyvim` skill to pass it for my window.
- ## How it is checked
	- `test/nvim-marksman-restarts-after-early-exit.sh` in my dotfiles checks the single quiet restart, and `test/tmux-ai-lazyvim-marksman-flag.sh` checks that `--marksman` leaves Marksman on; each fails against the code before its pull request.
