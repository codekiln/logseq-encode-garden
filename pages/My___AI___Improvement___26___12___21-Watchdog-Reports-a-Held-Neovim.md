logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- `nvim:watchdog` asks each Neovim for its mode and prints any that has not answered or has waited at a prompt for 10 minutes, or holds over 1 GB, with its pane; with `--notify` it messages the main manager once per Neovim and state, and never sends keys or kills. On Omarchy a timer runs it every 5 minutes. The class: a stuck editor that nobody notices until it takes memory from the rest of the machine.
- ## Why
	- [dotfiles#863 watchdog: report a Neovim held at a prompt](https://github.com/codekiln/dotfiles/issues/863), 2026-12-21: two Neovims had waited at a prompt for 14 hours, one at 2 GB, and nothing told me before it set off memory kills.
- ## Where it lives
	- [dotfiles#866 report a Neovim held at a prompt, silent, or over 1 GB](https://github.com/codekiln/dotfiles/pull/866), for [dotfiles#863](https://github.com/codekiln/dotfiles/issues/863).
- ## How it is checked
	- `test/nvim-watchdog.sh`, run by Lefthook.
