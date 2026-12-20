see-also:: [[tmux/Pane/Zoom]]

- # snacks.nvim zoom
	- The full-screen mode of [[nvim/Plugin/snacks.nvim/Zen]]. `Snacks.zen.zoom()` opens the current buffer in a floating window as wide and tall as the whole Neovim screen, so one window of a split layout fills the screen until you close it. It is the Neovim counterpart of [[tmux/Pane/Zoom]], which does the same for a [[tmux/Pane]].
	- [[LazyVim]] maps it to `<leader>uZ` and `<leader>wm` ([[LazyVim/Keyshort/Window/Maximize-the-Current-Window]]). Either key, or `<leader>uz`, closes it again.
	- ## How it differs from Zen
		- It runs `Snacks.zen()` with the `zoom` options from `lua/snacks/zen.lua` at commit `c3c86b1f`:
			- ~~~lua
			  zoom = {
			    toggles = {},
			    center = false,
			    show = { statusline = true, tabline = true },
			    win = {
			      backdrop = false,
			      width = 0, -- full width
			    },
			  },
			  ~~~
		- Full width (`width = 0`) and full height, with no backdrop, since nothing is left behind the float to dim.
		- The statusline and tabline stay visible, and no toggles change: dimming and git signs stay as they were.
		- The view is copied from the window underneath instead of centering the cursor line.
		- A small `▍ zoom` indicator, the `zoom_indicator` style, sits in the top-right corner while it is open.
		- Options set under `zen.win` in a config, such as codekiln's 100-column width, don't reach zoom, which takes its own `zen.zoom` table.
	- ## Source
		- `Snacks.toggle.zoom()` in `lua/snacks/toggle.lua` registers the toggle "Zoom Mode"; LazyVim v16.0.3 maps it with `Snacks.toggle.zoom():map("<leader>wm"):map("<leader>uZ")` in [lua/lazyvim/config/keymaps.lua line 202](https://github.com/LazyVim/LazyVim/blob/v16.0.3/lua/lazyvim/config/keymaps.lua#L202).
