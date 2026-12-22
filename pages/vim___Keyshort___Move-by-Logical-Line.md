logseq-entity:: [[Logseq/Entity/Keyshort]], [[Logseq/Entity/Card]]
see-also:: [[vim/Keyshort/Move by Display Line]], [[vim/Keyshort/Move by Line Number]], [[LazyVim/Q/How-do-I-move-down-a-logical-line-when-j-moves-by-visual-line]], [[nvim/Plugin/snacks.nvim/Picker/Keyshort/Move-Through-Results]]

- [[Keyshort]] [[vim]] [[vim/Keyshort]]
	- **Move down one logical (buffer) line, keeping the column** [[Card]]
		- Shortcut: `<C-n>` ([[⌃]] + [[Key/N]])
		- Shortcut: `1j` (1, J)
		- Description: `:help CTRL-N` lists `<C-n>` as the same motion as `j`, and a count makes `j` logical even where it's mapped to `gj`. On a wrapped line both skip the rest of its screen rows.
	- **Move up one logical (buffer) line, keeping the column** [[Card]]
		- Shortcut: `<C-p>` ([[⌃]] + P)
		- Shortcut: `1k` (1, K)
		- Description: The upward pair of `<C-n>` and `1j`, per `:help CTRL-P`.
	- **Move down one logical line, to its first non-blank character** [[Card]]
		- Shortcut: `+` ([[+]])
		- Shortcut: `<CR>` ([[⏎]])
		- Description: A linewise motion, `:help +`, that lands on the first non-blank, so in a Logseq page it lands on the next block's `-` bullet.
	- **Move up one logical line, to its first non-blank character** [[Card]]
		- Shortcut: `-` ([[-]])
		- Description: The upward pair of `+`, per `:help -`.
	- [[My Note]]
		- In [[LazyVim]] a bare `j` and `k` move by display line: [[LazyVim/Keyshort/Move-by-Display-Line]]. None of these keys is remapped there, so they stay logical.
		- In a [[nvim/Plugin/snacks.nvim/Picker]], such as Grep, `<C-n>` and `<C-p>` move the selection through the results instead: [[nvim/Plugin/snacks.nvim/Picker/Keyshort/Move-Through-Results]].
