logseq-entity:: [[Logseq/Entity/Term]]

- # semanticTokens
	- A [[LSP]] server capability (`textDocument/semanticTokens`) that tells the client the type of each span of text, such as `class`, `string` or `keyword`, so the editor can colour text by what the server knows about it.
	- [[nvim]] draws a token with `@lsp.type.<type>.<filetype>` and a modifier with `@lsp.mod.<modifier>.<filetype>`. An `LspTokenUpdate` autocommand can draw one client's tokens with another group through `vim.lsp.semantic_tokens.highlight_token`.
	- `lsg lsp` sends tokens for links, tags, block references, property keys, task markers and highlighted text; [[Person/codekiln/GitHub/dotfiles]] draws its highlighted text with Logseq's yellow background.
