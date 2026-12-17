logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[nvim/LSP/foldingRange]]

- # Why doesn't a `collapsed:: true` block fold in [[LazyVim]] after the page reloads?
	- Asked [[2026-12-15 Tue]], when a heading marked `collapsed:: true` on [[Spotify/Report/26/12/TUI-and-CLI-Clients-in-December-2026]] showed open in LazyVim.
	- ## [[AI Answer]]
		- **Short answer:** [[Person/codekiln/GitHub/logseq-gardener]] supports it; the Neovim side loses it on reload. `lsg lsp` 0.0.124 returns the block as a folding range of kind `region`, which is what `vim.lsp.foldclose("region")` closes. The dotfiles' `logseq-gardener.lua` switches the window to `vim.lsp.foldexpr()` and closes regions once, on `LspAttach` and the first folding answer. When the file changes on disk and Neovim reloads it, LazyVim's Tree-sitter `FileType` handler puts back `v:lua.LazyVim.treesitter.foldexpr()`, and nothing closes the regions again.
		- **Seen** in the LazyVim pane, Neovim 0.13.0: after setting the window's `foldexpr` to `v:lua.vim.lsp.foldexpr()`, `:edit` left it at `v:lua.LazyVim.treesitter.foldexpr()`. Asking `lsg` for folding ranges on the report returned `12-21:region` for the collapsed heading, zero-based lines.
		- **Why the reload undoes it, from reading the code:** LazyVim sets fold options through `LazyVim.set_default`, which treats a value LazyVim itself has registered as a default, `vim.lsp.foldexpr()` among them, as safe to replace; this wasn't traced step by step. The one-shot `foldclose` in `logseq-gardener.lua` deletes its own autocommand after the first answer, so a block that gains `collapsed:: true` later, or a reload, stays open.
		- **By hand:** `:setlocal foldexpr=v:lua.vim.lsp.foldexpr()`, then `zx`, then `:lua vim.lsp.foldclose("region")`.
		- **Fix in the dotfiles:** in `chezmoi/dot_config/nvim/lua/plugins/logseq-gardener.lua`, reapply the LSP `foldexpr` after LazyVim's `FileType` handler on every `BufReadPost` of a garden page, and run `vim.lsp.foldclose("region")` after each reload's first folding answer, not only the first one.
