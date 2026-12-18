logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- `mise run tmux:show-page` and `tmux:ai-lazyvim` find the Neovim already in an agent's tmux window on macOS and open the page there, instead of deleting its socket and starting a second Neovim. Either task now fails when a window ends up with two Neovims.
- ## Why
	- I saw two LazyVims in one window and objected, against [[My/AI/Rule/Tmux/Window/Max-One-Neovim]]. It happened in several windows built by `tmux:ai-lazyvim --pane` this morning.
	- The lookup task used a Bash 4 feature that macOS's Bash 3.2 rejects, and it never searched the socket path where `ai-lazyvim` starts its Neovims, so every lookup came back empty.
- ## Where it lives
	- [dotfiles#610 show-page keeps a live Neovim socket and finds Neovims on macOS](https://github.com/codekiln/dotfiles/pull/610) fixes `tmux:window-nvim`, `tmux:show-page` and `tmux:ai-lazyvim`.
	- [[My/AI/Rule/Tmux/Window/Max-One-Neovim]] is the rule the tasks now hold.
- ## How it is checked
	- A test in my dotfiles runs with macOS's socket layout and covers the `--pane` case; it fails when a window holds two Neovims after either task runs.
