logseq-entity:: [[Logseq/Entity/Software/Option]]

- ### [`'swapfile'`](https://neovim.io/doc/user/options.html#'swapfile')
	- An [[nvim]] option, on by default, that keeps a copy of each buffer's text in a swap file, so unsaved edits survive a Neovim that crashes or is killed. Its short name is `'swf'` and it is local to a buffer. Swap files go in `'directory'`, by default `$XDG_STATE_HOME/nvim/swap//`, where the trailing `//` names each file after its full path.
	- Neovim writes the swap file after `'updatetime'` milliseconds without typing, and after `'updatecount'` characters. [[LazyVim]] sets `updatetime = 200` ([LazyVim v16.0.3 `options.lua` line 111](https://github.com/LazyVim/LazyVim/blob/v16.0.3/lua/lazyvim/config/options.lua#L111)), so the swap file holds text up to the last short pause.
	- When a file's swap file already exists, Neovim runs the `SwapExists` event and, if nothing answers it, shows the `E325: ATTENTION` prompt. Since Neovim 0.10 its default `nvim.swapfile` autocommand answers "Edit anyway" with a `W325` notice when the swap file belongs to a running Neovim, so the prompt is left for a swap file whose Neovim is gone. `swapinfo()` reports the owner's `pid`, 0 when it isn't running, and `dirty`, 1 when the buffer had unsaved changes.
	- The `'shortmess'` flag `A` hides the E325 message, and it skips the `SwapExists` event too.
	- `:recover` or `nvim -r <swapfile>` reads the text back out of a swap file.
	- My dotfiles answer every swap file in `lua/config/recover_unsaved.lua`: quietly for a running Neovim, and by putting a killed Neovim's unsaved text back in the buffer when the file is opened again ([codekiln/dotfiles#848 · feat(nvim): restore a killed Neovim's unsaved text from its swap file](https://github.com/codekiln/dotfiles/pull/848)).
