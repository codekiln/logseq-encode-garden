see-also:: [[My/Pref/Dev/AI/Workflow/tmux-AI-LazyVim]], [[My/Pref/Dev/Tool/tmux/Basic Prefs]]

- I almost never want more than one [[nvim]] instance in a [[tmux/Window]].
- An agent that wants to show me a file opens it in the Neovim already in its window, and starts a new Neovim pane only when the window has none.
- # Why
	- I read and act on what an agent shows me in the Neovim beside it. A second Neovim splits the window into narrower panes, hides which one is mine, and leaves a stray instance for me to close.
	- Agents keep opening a second Neovim beside mine. Each time costs me the same cleanup.
- # How agents do it
	- Look before splitting: list the window's panes and find any Neovim in them, whatever started it.
		- Every Neovim server answers `nvim --server <socket> --remote-expr '$TMUX_PANE'` with the [[tmux/Pane]] it runs in. Asking each socket under `$XDG_RUNTIME_DIR/nvim.*` finds the window's Neovim even after a `:restart`, when the server has left the pane's process tree.
		- Open the file there with `nvim --server <socket> --remote <file>`, which keeps any unsaved buffer open.
	- The global mise tasks `tmux:show-page` and `tmux:ai-lazyvim` in my dotfiles do this lookup, so an agent that uses them gets it for free.
	- When the window has more than one Neovim, use the one that had focus last, and close none of them.
	- After renaming or deleting a file that the window's Neovim has open, wipe that buffer there with `:bwipeout`, unless it has unsaved changes. A buffer left on a missing file shows up as a duplicate in my buffer list.
- # The exception
	- A second Neovim is fine when I ask for one, such as two files side by side in separate instances.
