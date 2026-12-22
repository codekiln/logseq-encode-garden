logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- `tmux:show-page` and `tmux:ai-lazyvim --pane` find the window's Neovim with the new `tmux:window-nvim`, whatever started it, and open the file there; they split a pane only when the window has none. The class: tasks that look for only the Neovim they started, so they miss mine and start a second.
- ## Why
	- [dotfiles#580 tmux tasks open a second Neovim when the window already has one](https://github.com/codekiln/dotfiles/issues/580), 2026-12-18: I want one Neovim per tmux window nearly always, and agents had opened a second one five or more times.
- ## Where it lives
	- [dotfiles#581 reuse the Neovim already in the window](https://github.com/codekiln/dotfiles/pull/581) adds `tmux:window-nvim` and changes both tasks, for [dotfiles#580](https://github.com/codekiln/dotfiles/issues/580).
	- [logseq-encode-garden#732 simplify](https://github.com/codekiln/logseq-encode-garden/pull/732) and [logseq-encode-garden#733 rename to My/AI/Rule/Tmux/Max-One-Nvim-Per-Window](https://github.com/codekiln/logseq-encode-garden/pull/733) moved the rule into My/AI/Rule, where every agent reads it at startup; it is now [[My/AI/Rule/Tmux/Window/Max-One-Neovim]].
	- [dotfiles#583](https://github.com/codekiln/dotfiles/pull/583), [dotfiles#584](https://github.com/codekiln/dotfiles/pull/584) and [dotfiles#585](https://github.com/codekiln/dotfiles/pull/585) point the dotfiles' links at each new name.
- ## How it is checked
	- `test/tmux-one-neovim-per-window.sh` in the dotfiles.
