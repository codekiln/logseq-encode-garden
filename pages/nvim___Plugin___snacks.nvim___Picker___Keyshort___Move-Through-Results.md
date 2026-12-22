logseq-entity:: [[Logseq/Entity/Keyshort]], [[Logseq/Entity/Card]]
see-also:: [[vim/Keyshort/Move-by-Logical-Line]], [[nvim/Plugin/snacks.nvim/Picker/Q/How-can-I-scroll-right-in-a-snacks-picker-list-with-keyboard-shortcuts]]

- [[Keyshort]] [[nvim/Plugin/snacks.nvim/Picker]] [[LazyVim]]
	- **In a snacks picker, such as Grep (`<leader>/`), select the next result without leaving the search input** [[Card]]
		- Shortcut: `<C-n>` ([[⌃]] + [[Key/N]])
		- Shortcut: `<C-j>` ([[⌃]] + J)
		- Description: Both run the picker action `list_down`, in Insert and Normal mode in the input window and in the list window, so you can keep typing the query between moves.
	- **In a snacks picker, such as Grep (`<leader>/`), select the previous result without leaving the search input** [[Card]]
		- Shortcut: `<C-p>` ([[⌃]] + P)
		- Shortcut: `<C-k>` ([[⌃]] + K)
		- Description: Both run `list_up`, the upward pair of `<C-n>` and `<C-j>`.
	- [[My Note]]
		- In a normal buffer `<C-n>` and `<C-p>` move by logical line: [[vim/Keyshort/Move-by-Logical-Line]]. The picker binds them buffer-locally, so inside a picker they move the selection instead.
	- ## Source
		- [snacks.nvim `lua/snacks/picker/config/defaults.lua`](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/config/defaults.lua#L251-L254) binds `<c-j>` and `<c-n>` to `list_down` and `<c-k>` and `<c-p>` to `list_up` with `mode = { "i", "n" }` in the input window, and the same four keys again in the [list window](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/config/defaults.lua#L305-L308), as of commit `c3c86b1`.
