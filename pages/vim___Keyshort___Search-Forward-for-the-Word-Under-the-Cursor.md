logseq-entity:: [[Logseq/Entity/Keyshort]], [[Logseq/Entity/Card]]
see-also:: [[vim/Q/How-can-I-go-to-the-next-and-previous-occurrence-of-the-word-under-the-cursor-in-vim-neovim-or-LazyVim]]

- [[Keyshort]] [[vim]] [[vim/Keyshort]]
	- **Search Forward for the Word Under the Cursor** [[Card]]
		- Shortcut: `*` ([[*]])
		- Description: Jumps to the next whole-word match of the word under the cursor and remembers it as the last search, so `n` ([[Key/N]]) and `N` ([[⇧]] + [[Key/N]]) keep stepping. It searches for the word as plain text, so `cat` does not match `category`.
		- Related: `g*` ([[Key/G]] [[*]]) is the same search without the whole-word rule, so `get` also matches `target`.
		- The [[Mnemonic]]: `g` ([[Key/G]]) for **g**eneral, a looser match.
	- [[My Note]]
		- Neovim's `:help star` says this uses `ignorecase` but not `smartcase`. In Visual mode it searches for the selected text.
		- In a file with a language server, LazyVim's `]]` ([[Key/Right-Square-Bracket]] [[Key/Right-Square-Bracket]]) and `[[` ([[Key/Left-Square-Bracket]] [[Key/Left-Square-Bracket]]) step between uses of one symbol, not between spellings of a word; see [[LazyVim/Keyshort/LSP/Navigation]].
