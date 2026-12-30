logseq-entity:: [[Logseq/Entity/Keyshort]], [[Logseq/Entity/Card]]
see-also:: [[vim/Q/How-can-I-go-to-the-next-and-previous-occurrence-of-the-word-under-the-cursor-in-vim-neovim-or-LazyVim]]

- [[Keyshort]] [[vim]] [[vim/Keyshort]]
	- **Go to the Next Match of the Last Search** [[Card]]
		- Shortcut: `n` ([[Key/N]])
		- Description: Repeats the last `/`, `?` ([[?]]), `*` ([[*]]) or `#` ([[#]]) search. In plain Vim it goes in that search's own direction, so after `#` it goes backward. LazyVim remaps `n` to always go forward.
	- [[My Note]]
		- After `*` on a word, `n` and `N` ([[⇧]] + [[Key/N]]) walk through its matches. They do not follow LazyVim's `]]` ([[Key/Right-Square-Bracket]] [[Key/Right-Square-Bracket]]) and `[[` ([[Key/Left-Square-Bracket]] [[Key/Left-Square-Bracket]]) jumps, which leave the last search alone; see [[LazyVim/Keyshort/LSP/Navigation]].
