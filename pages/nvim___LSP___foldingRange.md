logseq-entity:: [[Logseq/Entity/Term]]

- # foldingRange
	- A [[LSP]] server capability (`textDocument/foldingRange`) that returns the line ranges a client can fold, each with an optional kind (`comment`, `imports` or `region`) and the text to show for the closed fold.
	- Neovim folds from it with `foldexpr=v:lua.vim.lsp.foldexpr()`, and `vim.lsp.foldclose(kind, win)` closes every range of one kind, for example the blocks a server marks `region`.
	- Neovim builds a buffer's fold state the first time it evaluates `vim.lsp.foldexpr()`, so `vim.lsp.foldclose()` called before that closes nothing. Calling it after the first `textDocument/foldingRange` response, from an `LspRequest` autocommand, works.
	- [[Person/codekiln/GitHub/logseq-gardener]]'s `lsg lsp` answers it from v0.0.55 with one fold per Logseq block, and gives blocks that write `collapsed:: true` the kind `region`.
	- Docs: [Neovim `vim.lsp.foldclose()`](https://neovim.io/doc/user/lsp.html#vim.lsp.foldclose())
