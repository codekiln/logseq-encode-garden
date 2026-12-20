logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[lsg/Q/Is-there-a-way-to-add-more-space-between-Logseq-blocks-in-LazyVim]]

- # How might we customize [[nvim/Plugin/snacks.nvim/Zen]] with [[Person/codekiln/GitHub/logseq-gardener]] so Zen mode integrates more carefully with lsg?
	- ## [[AI Answer]]
		- **Short answer:** Zen already keeps lsg's block folds and inlay hints, and lsg puts nothing in the sign column, so the base works. The useful additions are hooks that switch lsg's display while writing, which [logseq-gardener#1363](https://github.com/codekiln/logseq-gardener/issues/1363) makes possible through Zen's `toggles` table; a width check against the static site; and keys for focusing one block.
		- ## What already works
			- Checked in headless Neovim on 2026-12-20 with lsg 0.0.137 attached to a garden page: the Zen float kept `foldmethod=expr` and `foldexpr=v:lua.vim.lsp.foldexpr()`, so lsg's block folds work inside Zen, and inlay hints stayed on.
			- lsg places no signs: nothing in its `lua/lsg/` calls `sign_place` or sets `signcolumn`. The marks in the sign column come from [[nvim/Plugin/gitsigns.nvim]] and diagnostics, which Zen's `git_signs = false` toggle and codekiln's `signcolumn = "no"` already hide.
		- ## Switching lsg's display with `on_open` and `on_close`
			- `on_open(win)` runs after Zen opens and `on_close(win)` after it closes, so either can switch something on for the writing session only.
			- **Code lenses.** lsg shows a namespace page's child count on its first line (`codelens = true` in `M.defaults`). `on_open` can call `vim.lsp.codelens.enable(false, { bufnr = win.buf })` and `on_close` turn it back on. [logseq-gardener#1363](https://github.com/codekiln/logseq-gardener/issues/1363) asks lsg to register these settings as Snacks toggles, so a config could write `toggles = { lsg_codelens = false }` instead, and Zen would put them back itself.
			- **Inlay hints.** A block reference's text after the reference is an inlay hint, so Zen's existing `inlay_hints = false` toggle hides it. That trades context for quiet; most writing wants the hints kept.
			- **Finished-task line.** [logseq-gardener#1310](https://github.com/codekiln/logseq-gardener/issues/1310) adds an option to draw `DONE` blocks without a line through them. Once it exists, the same hook or toggle could switch it for Zen only.
			- **Space between blocks.** Neither lsg nor codekiln's config draws block gaps yet. The extmark virtual lines from [[lsg/Q/Is-there-a-way-to-add-more-space-between-Logseq-blocks-in-LazyVim]] could be drawn in `on_open` and cleared in `on_close`, so the gaps appear only while writing.
		- ## Matching the static site's reading column
			- lsg's static site sets `main{max-width:810px}` with `padding-inline:32px` and a 16px Source Sans 3 font (`BASE_STYLES` in `crates/logseq-gardener-sdk/src/site/mod.rs`), which leaves 746px of text. Estimating the font's average letter at about 7.5px, that is around 100 characters a line, so codekiln's 100-column [[nvim/Plugin/snacks.nvim/Option/zen.win.width]] is close. A monospaced column holds fewer letters a line than the same width of proportional text, so this is an estimate, not an equivalence.
		- ## Focusing one block
			- Zen dims around the current scope, not the current block: Snacks.dim picks 5 to 20 lines by indentation, which in a Logseq page is usually the block and its siblings.
			- With lsg's block folds, `zMzv` in Zen closes every block and opens only the ones around the cursor.
			- Logseq's own block focus, clicking a bullet to show only that block and its children, has no lsg equivalent yet; [logseq-gardener#1326](https://github.com/codekiln/logseq-gardener/issues/1326) plans one. Opened inside Zen, it would give one block in a centered column.
