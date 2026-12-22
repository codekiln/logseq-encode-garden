logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/Why-doesnt-a-collapsed-block-fold-after-the-page-reloads]], [[nvim/Plugin/snacks.nvim/Indent]]

- # Why doesn't a collapse show the entire text of the line that the fold is on?
	- Asked [[2026-12-21 Mon]], when the closed fold on the `LazyVim plugins` block of [[2026-12-20 Sun]] read `yVim plugins` in [[LazyVim]].
	- ## [[AI Answer]]
		- **Short answer:** the text is all there, but [[nvim/Plugin/snacks.nvim/Indent]]'s guides are drawn on top of it. [[Person/codekiln/GitHub/logseq-gardener]] draws the fold line from column 0 without the block's indent, and the guides still go where the indent would be, so they cover its first letters. It's an lsg bug, filed as [codekiln/logseq-gardener#1427 A closed fold's text loses its first characters under LazyVim's indent guides](https://github.com/codekiln/logseq-gardener/issues/1427), which holds the repro and a fix.
		- **How the line gets drawn:**
			- lsg's Neovim plugin sets `foldtext` to `v:lua.vim.lsp.foldtext()` (`lua/lsg/display.lua` in v0.0.159).
			- `lsg lsp` sends each block's folding range with `collapsedText` set to the block's first line without its indent and without `- ` (`folding.rs` and `outline.rs`, `without_dash`).
			- Neovim 0.13's `vim.lsp.foldtext()` draws that `collapsedText` at the start of the window's text area (`runtime/lua/vim/lsp/_folding_range.lua`).
			- Snacks indent draws a guide every `shiftwidth` columns of the buffer line's indent, as overlay virtual text at a fixed window column (`virt_text_win_col` in `snacks/indent.lua`). On a closed fold that line is `\t\t- LazyVim plugins`, so guides land at columns 0 and 2, over `L` and `z`.
		- **Seen** in a Neovim 0.13.0 with codekiln's LazyVim config, capped at 1 GB, on a scratch graph: closing the fold showed `│a│yVim plugins`; `vim.lsp.foldtext(3)` returned `{ { "LazyVim plugins", { "@spell.markdown" } } }`; after `Snacks.indent.disable()` the line read `LazyVim plugins` in full, though still at column 0 instead of at its block's indent. The `>` and blanks in codekiln's screenshot are the same overlays with other characters.
		- **Until the fix lands:** `:lua Snacks.indent.disable()` shows the whole text; LazyVim's `<leader>ug` toggles indent guides.
		- **The fix** in [codekiln/logseq-gardener#1427](https://github.com/codekiln/logseq-gardener/issues/1427): put the line's indent back in front of the fold text, as spaces of its display width, so the guides land on blanks the way they do on an open line.
		- Related keys: [[vim/Keyshort/Fold]].
