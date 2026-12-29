logseq-entity:: [[Logseq/Entity/Keyshort]], [[Logseq/Entity/Card]]
see-also:: [[vim/Q/How-can-I-go-to-the-next-and-previous-occurrence-of-the-word-under-the-cursor-in-vim-neovim-or-LazyVim]]

- [[Keyshort]] [[vim]] [[vim/Keyshort]] [[vim/Keyshort/Search]]
	- **Go to the Next Match of the Last Search** [[Card]]
		- Shortcut: `n`
		- Description: Repeats the last `/`, `?`, `*` or `#` search. In plain Vim it goes in the search's own direction, so after `#` it goes backward. LazyVim remaps `n` to always go forward.
	- **Go to the Previous Match of the Last Search** [[Card]]
		- Shortcut: `N`
		- Description: Repeats the last search in the opposite direction. LazyVim remaps `N` to always go backward and opens any fold around the match.
		- The [[Mnemonic]]: `N` is the opposite of `n`.
	- [[My Note]]
		- After `*` on a word, `n` and `N` walk through its matches. They do not follow `]]` and `[[` jumps, which leave the search register alone; see [[LazyVim/Keyshort/LSP/Navigation]].
