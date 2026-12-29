logseq-entity:: [[Logseq/Entity/Keyshort]], [[Logseq/Entity/Card]]
see-also:: [[vim/Q/How-can-I-go-to-the-next-and-previous-occurrence-of-the-word-under-the-cursor-in-vim-neovim-or-LazyVim]]

- [[Keyshort]] [[vim]] [[vim/Keyshort]] [[vim/Keyshort/Search]]
	- **Search Forward for the Word Under the Cursor** [[Card]]
		- Shortcut: `*`
		- Description: Jumps to the next whole-word match of the word under the cursor, and makes it the current search, so `n` and `N` keep stepping. It is a plain-text search for `\<word\>`, so `cat` does not match `category`.
	- **Search Backward for the Word Under the Cursor** [[Card]]
		- Shortcut: `#`
		- Description: The same search as `*`, but it jumps to the previous match first.
	- **Search for the Word Under the Cursor, Including Inside Longer Words** [[Card]]
		- Shortcut: `g*` forward, `g#` backward
		- Description: Like `*` and `#`, but without the word boundaries, so `get` also matches `target`.
		- The [[Mnemonic]]: `g` for **g**eneral, a looser match than the whole-word one.
	- [[My Note]]
		- Neovim's `:help star` says these use `ignorecase` but not `smartcase`. In Visual mode they search for the selected text.
		- In a file with a language server, LazyVim's `]]` and `[[` step between uses of a symbol instead of between spellings of a word; see [[LazyVim/Keyshort/LSP/Navigation]].
