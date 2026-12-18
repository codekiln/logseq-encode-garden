logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/How do I see more of a long filename in the snacks.nvim Explorer sidebar (<leader>e)?]]

- # In [[LazyVim]], is there a keyboard shortcut to expand the width of the [[nvim/Plugin/snacks.nvim/Explorer]]?
	- ## [[My Answer]]
		-  AI answer is right.
		- > `<A-m>`: the snacks picker's `toggle_maximize`
			- this is the most practical way to quickly see more of the filename.
	- ## [[AI Answer]]
		- **Short answer:** yes, three ways. The explorer is an ordinary split, so Neovim's window-width keys work on it, and snacks keeps its layout in step with the new width.
			- `<C-Right>` / `<C-Left>`: LazyVim's own keymap, "Increase Window Width" / "Decrease Window Width", 2 columns per press (`vertical resize ±2`). Press it with the cursor in the explorer.
			- `<C-w>>` / `<C-w><`: Neovim's built-in widen / narrow by one column; give it a count for bigger steps, e.g. `20<C-w>>`. `60<C-w>|` sets the width to exactly 60 columns.
			- `<A-m>` ([[Key/Meta]], [[Key/M]]): the snacks picker's `toggle_maximize`, which makes the explorer full screen; press it again to go back to the sidebar.
		- The wider width lasts until the explorer closes; it opens at the configured width (40 columns by default) the next time. To change that default, see the `see-also::` page.
		- **Sources**, read in the installed plugins on 2026-12-17:
			- LazyVim `lua/lazyvim/config/keymaps.lua` maps `<C-Left>` and `<C-Right>` to `vertical resize -2` and `+2`.
			- snacks.nvim (c3c86b1f) `lua/snacks/picker/config/defaults.lua` binds `<a-m>` to `toggle_maximize` in the picker's input and list windows; `lua/snacks/layout.lua` has a `WinResized` handler that grows the layout's root window by however much one of its windows was resized, so a manual resize sticks rather than snapping back.
			- [Neovim window docs](https://neovim.io/doc/user/windows.html#window-resize) for `CTRL-W >`, `CTRL-W <` and `CTRL-W |`.
