logseq-entity:: [[Logseq/Entity/Keyshort]], [[Logseq/Entity/Card]]
see-also:: [[nvim/Plugin/snacks.nvim/Picker/Keyshort/Toggle-Maximize]], [[nvim/Plugin/snacks.nvim/Picker/Q/How-can-I-scroll-right-in-a-snacks-picker-list-with-keyboard-shortcuts]]

- [[Keyshort]] [[nvim/Plugin/snacks.nvim/Picker]] [[LazyVim]]
	- **In a snacks picker, such as the buffer picker or Files, hide or show the preview so the list gets the full width** [[Card]]
		- Shortcut: `<A-p>` ([[⌥]] + [[Key/P]])
			- [[Mnemonic]]: **p**review.
		- Description: Runs the picker action `toggle_preview`, in Insert and Normal mode in the input and in the list window. With the preview hidden the list is as wide as the picker, so long paths are cut off less. Press it again to bring the preview back.
	- [[My Note]]
		- Snacks shortens each path in the list to the width of the list column (`formatters.file.truncate = "center"`, `min_width = 40`), and that column is narrow while the preview takes half the picker. Hiding the preview is the quick fix for the ellipsis in the middle of a path; [[nvim/Plugin/snacks.nvim/Picker/Keyshort/Toggle-Maximize]] widens it further.
	- ## Source
		- [snacks.nvim `lua/snacks/picker/config/defaults.lua`](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/picker/config/defaults.lua#L244) binds `<a-p>` ([[⌥]] + [[Key/P]]) to `toggle_preview` with `mode = { "i", "n" }` in the input window, and the same key in the [list window](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/picker/config/defaults.lua#L299), as of commit `f0b53692` (2026-12-24).
