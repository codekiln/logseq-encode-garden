logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[vim/Keyshort/Buffer]], [[LazyVim/Keyshort/Buffer]]

- # Is there an easy way to flip between the current [[vim/Buffer]] and the last buffer, similar to [[tmux]]'s `<leader>;`, whether in [[vim]] or [[LazyVim]]?
	- ## [[AI Answer]]
		- **Short answer:** `<C-^>` (Ctrl and `6`) in any vim. [[LazyVim]] adds `<leader>bb` and ``<leader>` `` for the same thing. Each press goes to the buffer you were in before, and the next press comes back.
		- **Vim and Neovim: `<C-^>`**
			- It edits the alternate file, which vim keeps as the last buffer you left. Pressing it again swaps back, so two presses return you where you started, like tmux's `<prefix> ;`.
			- `:e #` does the same as a command; `#` is the name of the alternate file.
			- The card for it is on [[vim/Keyshort/Buffer]].
		- **LazyVim: `<leader>bb` and ``<leader>` ``**
			- Both run `:e #`, described as "Switch to Other Buffer". `<leader>bb` sits in the `<leader>b` buffer group beside `<leader>bd`; ``<leader>` `` is the shorter chord.
			- `<C-^>` still works in LazyVim; it isn't rebound.
		- **Where this differs from tmux**
			- tmux's `<prefix> ;` runs `last-pane`, the previously active pane in the current window. The window version is `<prefix> l`, `last-window`, on [[tmux/Keyshort/Window/Last Window]].
			- Vim remembers one alternate buffer per window. With splits open, `<C-^>` in each split goes back to that split's own last buffer.
			- `<S-h>` and `<S-l>` in LazyVim step through the buffer list in order instead; they reach the last buffer only when it happens to sit next to the current one.
		- **Sources**, read on 2026-12-20:
			- [[Answer/Official]] from Neovim's help, NVIM v0.13.0, `:help CTRL-^` (`runtime/doc/editing.txt`): "Edit the alternate file. Mostly the alternate file is the previously edited file. This is a quick way to toggle between two files. It is equivalent to ":e #"".
			- [LazyVim `lua/lazyvim/config/keymaps.lua` lines 34–39](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/config/keymaps.lua#L34-L39), the installed commit: `<leader>bb` and ``<leader>` `` map to `<cmd>e #<cr>`, and `<S-h>` / `<S-l>` to `:bprevious` / `:bnext`.
			- `man tmux` and `tmux list-keys -T prefix` for tmux 3.8a: `;` is bound to `last-pane`, "Move to the previously active pane", and `l` to `last-window`.
