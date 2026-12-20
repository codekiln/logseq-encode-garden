logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[nvim/Plugin/snacks.nvim/Zen]], [[lsg/Q/Is-there-a-way-to-add-more-space-between-Logseq-blocks-in-LazyVim]]

- # Does [[LazyVim]] have a focus mode, so on a wide monitor I can full-screen it and write in a centered column of readable width, maybe with more space between lines?
	- ## [[AI Answer]]
		- **Short answer:** yes. LazyVim ships [[nvim/Plugin/snacks.nvim/Zen]] on `<leader>uz`. It opens the buffer in a centered window of fixed width and dims the backdrop. For the whole screen, stack three keys: `Super+F` to full-screen the terminal, [[tmux/Prefix]] `z` to zoom the [[tmux/Pane]], then `<leader>uz`. More space between lines is the one part a terminal can't give.
		- ## The keys
			- | Step | Key | What it does |
			  | ---- | --- | ------------ |
			  | Full-screen the terminal | `Super+F` | [[Omarchy/Keyshort/Window/Full-Screen]]: the window covers the whole monitor, over the bar. `Super+Alt+F` keeps the bar. |
			  | Zoom the tmux pane ([[tmux/Pane/Zoom]]) | `C-b z` | [[tmux/Keyshort/Pane/Zoom Pane]]: the Neovim pane fills the tmux window and the agent pane beside it is hidden until you press it again. |
			  | Zen | `<leader>uz` | Opens the current buffer in a centered float; press it again to close. |
			  | [[nvim/Plugin/snacks.nvim/Zen/Zoom]] | `<leader>uZ` or `<leader>wm` | Maximizes the current Neovim split to the full width, without centering. Useful for code, not for prose. |
			- Sources: LazyVim v16.0.3 maps `Snacks.toggle.zoom():map("<leader>wm"):map("<leader>uZ")` and `Snacks.toggle.zen():map("<leader>uz")` in [lua/lazyvim/config/keymaps.lua lines 202–203](https://github.com/LazyVim/LazyVim/blob/v16.0.3/lua/lazyvim/config/keymaps.lua#L202-L203). Omarchy 4.6.1 binds `SUPER + F` to "Full screen" and `SUPER + ALT + F` to "Full width" in `/usr/share/omarchy/default/hypr/bindings/tiling.lua`. tmux 3.8a binds `prefix z` to `resize-pane -Z` (`tmux list-keys -T prefix z`); `man tmux` says "z  Toggle zoom state of the current pane."
		- ## What Zen does
			- From the [snacks.nvim zen docs](https://github.com/folke/snacks.nvim/blob/main/docs/zen.md) and `lua/snacks/zen.lua` at commit `c3c86b1f`:
				- Opens the buffer in a float of the `zen` style, `width = 120` columns by default, centered on the screen, with the rest of the screen behind a backdrop at `blend = 40`.
				- Hides the statusline and tabline (`show = { statusline = false, tabline = false }`).
				- Turns on the `dim` toggle, which dims every line outside the current scope, and turns git signs off. Each toggle is put back when Zen closes.
			- The float inherits `wrap` and `linebreak` from the window under it. In codekiln's config `wrap` is on in every file type (`config/options.lua` in the dotfiles) and LazyVim sets `linebreak` ([lua/lazyvim/config/options.lua line 82](https://github.com/LazyVim/LazyVim/blob/v16.0.3/lua/lazyvim/config/options.lua#L82)), so long Logseq blocks wrap at word boundaries inside the column instead of running off the edge.
		- ## Setting the width
			- Put a `zen.win.width` in a snacks.nvim spec. codekiln's dotfiles now set 100 columns and hide the number, sign and status columns in the Zen float only ([codekiln/dotfiles#835](https://github.com/codekiln/dotfiles/pull/835), `chezmoi/dot_config/nvim/lua/plugins/snacks-zen.lua`):
				- ~~~lua
				  return {
				    {
				      "folke/snacks.nvim",
				      opts = {
				        zen = {
				          win = {
				            width = 100,
				            wo = { number = false, relativenumber = false, signcolumn = "no", statuscolumn = "" },
				          },
				        },
				      },
				    },
				  }
				  ~~~
			- Checked in headless Neovim on a 300-column screen with that config: `<leader>uz`'s toggle opened a 100-column float at column 100 with `wrap` and `linebreak` on and no number, sign or status column; closing it left the main window's numbers and signs as they were.
			- A narrower column, such as 80, reads more like a book page, but a block nested three tabs deep loses its indent from that width.
			- To try a width before changing the config, run `:lua Snacks.zen({ win = { width = 80 } })`.
			- To keep Zen from dimming other blocks, add `toggles = { dim = false }` beside `win`.
		- ## `textwidth` and `colorcolumn`
			- Neither fits Logseq pages. `'textwidth'` breaks lines with real newlines as you type, and a Logseq block has to stay on one line, per [[My/AI/Rule/Markdown/Single Line Paragraphs]]. `'colorcolumn'` only draws a guide; the Zen window's own edge already does that.
		- ## Space between lines
			- A terminal can't change line height. [[nvim/Option/linespace]] adds pixels between lines only in a GUI such as [[Neovide]]; `:h 'linespace'` says "only in the GUI".
			- What a terminal can do:
				- Draw an empty virtual line above each Logseq block, from [[lsg/Q/Is-there-a-way-to-add-more-space-between-Logseq-blocks-in-LazyVim]]. That spaces blocks, not every line.
				- Raise the terminal's own line height, which applies to every program in it, not only to Zen.
		- ## Precedent
			- Zen is the latest of a line of Vim focus modes:
				- [[vim/Plugin/goyo.vim]] by Junegunn Choi: `:Goyo`, a centered 80-column window, "Distraction-free writing in Vim." Its README pairs it with limelight.vim for dimming.
				- [[nvim/Plugin/zen-mode.nvim]] by [[Person/Folke Lemaitre]]: `:ZenMode`, a 120-column float that hides the statusline.
				- [[nvim/Plugin/twilight.nvim]], also by Folke: dims the code around the current lines, the job limelight.vim did for Goyo. zen-mode.nvim starts it on open.
			- snacks.nvim's Zen folds both into one module, and its docs list zen-mode.nvim as a similar plugin.
