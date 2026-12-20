logseq-entity:: [[Logseq/Entity/Diataxis/Reference]]
see-also:: [[LazyVim/How-To/Write-in-Focus-Mode-on-a-Wide-Monitor]], [[LazyVim/Q/Does-LazyVim-have-a-focus-mode-for-writing-centered-at-a-readable-width]]

- # [Zen](https://github.com/folke/snacks.nvim/blob/main/docs/zen.md)
	- ## Overview
		- Zen is the distraction-free mode of [[nvim/Plugin/snacks.nvim]], by [[Person/Folke Lemaitre]]: "Zen mode • distraction-free coding." It opens the current buffer in a centered floating window of fixed width, puts a dimmed backdrop over the rest of the screen, hides the statusline and tabline, and switches a set of UI toggles while it is open.
		- [[LazyVim]] maps it to `<leader>uz` ([[LazyVim/Keyshort/UI/Toggle-Zen-Mode]]).
		- The same module has a second mode, [[nvim/Plugin/snacks.nvim/Zen/Zoom]], which fills the whole screen with the current window instead of centering it.
		- Sources: `lua/snacks/zen.lua`, `lua/snacks/toggle.lua` and `docs/zen.md` in snacks.nvim at commit `c3c86b1f` (tag `stable-2-gc3c86b1f`, 2026-12-11), the copy LazyVim installed; and `lua/lazyvim/config/keymaps.lua` in LazyVim v16.0.3, lines 156 and 202–203.
	- ## Zen and snacks.nvim's zoom
		- Both are one function, `Snacks.zen()`, with different options. `Snacks.zen.zoom()` calls `Snacks.zen()` with the `zoom` table below. Only one of the two can be open at a time; calling either while one is open closes it.
		- | | Zen | [[nvim/Plugin/snacks.nvim/Zen/Zoom]] |
		  | --- | --- | --- |
		  | LazyVim key | `<leader>uz` | `<leader>uZ`, `<leader>wm` |
		  | Width | 120 columns, centered | the whole screen (`width = 0`) |
		  | Backdrop | dimmed, `blend = 40` | none |
		  | Statusline and tabline | hidden | shown |
		  | Toggles | dimming on, git signs off | none |
		  | Cursor line | moved to the middle of the window (`center = true`) | kept where it was |
		  | Indicator | none | `▍ zoom` in the top-right corner |
	- ## Core Components
		- Every option sits under `opts.zen` of a snacks.nvim spec. Defaults below are from `lua/snacks/zen.lua`.
		- ### `toggles`
			- A table of [Snacks.toggle](https://github.com/folke/snacks.nvim/blob/main/docs/toggle.md) ids and the state each is set to while Zen is open. Each toggle's own state is saved when Zen opens and put back when it closes. An id with no registered toggle is skipped.
			- | Id | Default | What it switches | Registered by |
			  | --- | --- | --- | --- |
			  | `dim` | `true` | snacks.nvim's dimming of everything outside the current scope, the same toggle as `<leader>uD` | snacks.nvim |
			  | `git_signs` | `false` | the sign-column marks of [[nvim/Plugin/gitsigns.nvim]] | LazyVim's gitsigns spec, as a toggle named "Git Signs" |
			  | `mini_diff_signs` | `false` | the signs of mini.diff | LazyVim's mini-diff extra, not enabled in codekiln's config |
			  | `diagnostics` | commented out | [[LSP]] diagnostics | snacks.nvim |
			  | `inlay_hints` | commented out | LSP inlay hints in the current buffer | snacks.nvim |
			- Any other toggle id works too, such as `line_number` or `indent`. A `toggles` table passed in a call, as in `Snacks.zen({ toggles = { dim = false } })`, replaces the configured table instead of merging with it.
		- ### `center`
			- `true` for Zen: runs `zz` when the window opens, so the cursor line sits in the middle. `false` for zoom, which copies the view of the window underneath instead.
		- ### `show`
			- `show.statusline`, default `false`. The statusline can only be shown when `laststatus` is `3`, a single global statusline.
			- `show.tabline`, default `false`.
		- ### `win`
			- The float's [snacks.win](https://github.com/folke/snacks.nvim/blob/main/docs/win.md) options, on top of the `zen` style. The style's defaults:
				- `width = 120`: columns. `0` means the full width of the screen. See [[nvim/Plugin/snacks.nvim/Option/zen.win.width]].
				- `height = 0`: the full height, less the command line and any statusline or tabline that `show` keeps.
				- `backdrop = { transparent = true, blend = 40 }`: the dimmed layer behind the float. When the colorscheme has a transparent background, snacks turns `transparent` off so the backdrop still shows. `backdrop = false` removes it.
				- `enter = true`, `fixbuf = false`, `minimal = false`, `zindex = 40`, `keys = { q = false }` (`q` keeps its usual meaning and doesn't close the window), `wo = { winhighlight = "NormalFloat:Normal" }` (the float uses the normal background).
			- `win.wo` sets window options in the float only, such as `number` or `signcolumn`. Options not set there, such as `wrap`, `linebreak` and the fold settings, come from the window underneath.
		- ### `on_open` and `on_close`
			- `on_open(win)` runs after the float opens and the toggles are set. `on_close(win)` runs after the float closes and the toggles are put back. Both default to functions that do nothing. `win` is the [snacks.win](https://github.com/folke/snacks.nvim/blob/main/docs/win.md) object.
		- ### `zoom`
			- The options [[nvim/Plugin/snacks.nvim/Zen/Zoom]] uses in place of the ones above: `toggles = {}`, `center = false`, `show = { statusline = true, tabline = true }`, `win = { backdrop = false, width = 0 }`.
	- ## Technical Details
		- **Opening and closing.** `Snacks.zen()` toggles: a second call closes the float. LazyVim's keys go through `Snacks.toggle.zen()` and `Snacks.toggle.zoom()`, which report the float as on while it is valid, so [[which-key]] shows its state. Zen also closes when focus moves to another window that isn't a float.
		- **One buffer, two windows.** The float shows the same buffer as the window underneath. The cursor in the window underneath follows the cursor in the float, and a buffer opened inside the float becomes that window's buffer too, so closing Zen leaves you on the same line of the same file.
		- **Dimming.** The `dim` toggle runs [Snacks.dim](https://github.com/folke/snacks.nvim/blob/main/docs/dim.md), "Focus on the active scope by dimming the rest." The scope comes from Treesitter or from indentation, between `min_size = 5` and `max_size = 20` lines, with siblings included. In a Logseq page that is roughly the current block and its neighbours. It dims only normal file buffers.
	- ## In codekiln's config
		- `chezmoi/dot_config/nvim/lua/plugins/snacks-zen.lua` in the dotfiles, from [codekiln/dotfiles#835](https://github.com/codekiln/dotfiles/pull/835), sets the width to 100 columns and turns off the number, relative number, sign and status columns in the float only:
			- ~~~lua
			  zen = {
			    win = {
			      width = 100,
			      wo = { number = false, relativenumber = false, signcolumn = "no", statuscolumn = "" },
			    },
			  },
			  ~~~
		- It leaves `toggles`, `show`, the backdrop and the `zoom` table at their defaults, so Zen still dims and hides git signs.
		- Checked in headless Neovim with that config on 2026-12-20: `:nmap <leader>uz` lists `<Space>uz` "Toggle Zen Mode", and `<leader>uZ` and `<leader>wm` list "Toggle Zoom Mode". On a 300-column screen the Zen float was 100 columns wide at column 100, with no number or sign column and dimming on; closing it turned dimming off again. The snacks.nvim zoom float was 300 columns wide with no backdrop.
		- On a Logseq page with [[Person/codekiln/GitHub/logseq-gardener]] attached, the float kept lsg's block folds (`foldexpr=v:lua.vim.lsp.foldexpr()`) and its inlay hints. How Zen could work more closely with lsg: [[nvim/Plugin/snacks.nvim/Zen/Q/How-might-we-customize-snacks.nvim-Zen-with-logseq-gardener-so-Zen-mode-integrates-more-carefully-with-lsg]].
	- ## Precedent and twilight-style dimming
		- [[vim/Plugin/goyo.vim]] gave Vim a centered writing column, and limelight.vim dimmed the paragraphs around the cursor beside it. [[nvim/Plugin/zen-mode.nvim]] and [[nvim/Plugin/twilight.nvim]], both by Folke, did the same two jobs for Neovim as separate plugins.
		- snacks.nvim folds them into Zen and `Snacks.dim`. Twilight keeps `context = 10` lines around the cursor lit, widened to the enclosing Treesitter node. `Snacks.dim` lights the current scope instead, so the lit region follows the structure of the text. `<leader>uD` turns `Snacks.dim` on outside Zen ([[LazyVim/Keyshort/UI/Toggle]]).
		- snacks.nvim's docs list zen-mode.nvim and true-zen.nvim as similar plugins.
