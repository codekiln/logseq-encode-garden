logseq-entity:: [[Logseq/Entity/Software/Option]]
see-also:: [[Neovide]], [[lsg/Q/Is-there-a-way-to-add-more-space-between-Logseq-blocks-in-LazyVim]]

- ### [`'linespace'`](https://neovim.io/doc/user/options.html#'linespace')
	- An [[nvim]] option that adds pixels of space between screen lines. Its short name is `'lsp'`. It is a number, global, and its default is `0`.
	- It works only in a graphical front end such as [[Neovide]]. In a terminal, including [[Ghostty]] and [[tmux]], it does nothing, because a terminal draws text in fixed character cells whose height Neovim can't change.
	- ## What Neovim's help says
		- `:h 'linespace'`, in `runtime/doc/options.txt` of NVIM v0.13.0:
			- > 'linespace' 'lsp'	number	(default 0)
			  > global
			  > only in the GUI
			  > Number of pixel lines inserted between characters.  Useful if the font
			  > uses the full character cell height, making lines touch each other.
			  > When non-zero there is room for underlining.
			  > With some fonts there can be too much room between lines (to have
			  > space for ascents and descents).  Then it makes sense to set
			  > 'linespace' to a negative value.  This may cause display problems
			  > though!
		- "Characters" there means rows of characters: the space goes between lines.
	- ## Why only a GUI honours it
		- Neovim draws nothing itself. It sends a UI the grid of cells and a set of events, and the UI paints them. `'linespace'` reaches the UI as an `option_set` event, one of the "UI-related" options listed under `:h ui-option_set` in `runtime/doc/api-ui-events.txt` ([online](https://neovim.io/doc/user/api-ui-events.html#ui-option_set)).
		- The option's definition says the same: in [src/nvim/options.lua](https://github.com/neovim/neovim/blob/v0.13.0/src/nvim/options.lua) it carries `redraw = { 'ui_option' }`, so changing it only tells the attached UI, and Neovim's own grid is unchanged.
		- The built-in terminal UI ignores that event, since cell height belongs to the terminal emulator: `tui_option_set` in [src/nvim/tui/tui.c](https://github.com/neovim/neovim/blob/v0.13.0/src/nvim/tui/tui.c) handles `mousemoveevent`, `termguicolors`, `ttimeout`, `ttimeoutlen`, `verbose` and `termsync`, and has no branch for `linespace`. A GUI such as [[Neovide]] reads it and resizes its own rows.
	- ## How Neovide honours it
		- Neovide's docs list it under [Line spacing](https://neovide.dev/configuration.html#line-spacing) (source: [website/docs/configuration.md](https://github.com/neovide/neovide/blob/0.17.7/website/docs/configuration.md)): "Controls spacing between lines, may also be negative."
		- In the source at tag 0.17.7, the path from option to pixels is:
			- [src/bridge/events.rs](https://github.com/neovide/neovide/blob/0.17.7/src/bridge/events.rs) parses the `option_set` event named `"linespace"` into `GuiOption::LineSpace(f64)`.
			- [src/editor/mod.rs](https://github.com/neovide/neovide/blob/0.17.7/src/editor/mod.rs) queues a `DrawCommand::LineSpaceChanged` and redraws the screen.
			- [src/renderer/fonts/caching_shaper.rs](https://github.com/neovide/neovide/blob/0.17.7/src/renderer/fonts/caching_shaper.rs) stores the value in `update_linespace` and adds it to the font's line height. It refuses a value so negative that the font height plus linespace would be zero or less, logging "Linespace too negative, would make font invisible".
		- A non-zero value can leave gaps in box-drawing characters; Neovide's [Box Drawing](https://neovide.dev/config-file.html#box-drawing) settings draw those glyphs natively to close them.
	- ## Values
		- `0` — the default: no extra space.
		- A positive number — that many pixels added between every pair of lines.
		- A negative number — lines drawn closer together, for fonts that leave too much room.
	- ## Usage
		- Lua, in a [[LazyVim]] config such as `lua/config/options.lua`, applied only when running under Neovide:
			- ~~~lua
			  if vim.g.neovide then
			    vim.opt.linespace = 4
			  end
			  ~~~
		- Vimscript:
			- ~~~vim
			  set linespace=4
			  ~~~
		- Read the current value with `:set linespace?`.
	- ## Limits
		- It spaces every line evenly. It can't add space between [[Logseq]] blocks only; [[lsg/Q/Is-there-a-way-to-add-more-space-between-Logseq-blocks-in-LazyVim]] uses an extmark virtual line for that, which also works in a terminal.
