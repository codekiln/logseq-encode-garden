logseq-entity:: [[Logseq/Entity/Keyshort]], [[Logseq/Entity/Card]]
see-also:: [[nvim/Plugin/snacks.nvim/Picker/Keyshort/Toggle-the-Preview]], [[LazyVim/Q/Is-there-a-keyboard-shortcut-to-expand-the-width-of-the-snacks-file-explorer]]

- [[Keyshort]] [[nvim/Plugin/snacks.nvim/Picker]] [[LazyVim]]
	- **In a snacks picker, such as the buffer picker or the Explorer, make the picker fill the screen, and back** [[Card]]
		- Shortcut: `<A-m>` ([[⌥]] + [[Key/M]])
			- [[Mnemonic]]: **m**aximize.
		- Description: Runs the picker action `toggle_maximize`, in Insert and Normal mode in the input and in the list window. The picker takes the whole screen, so more of each row shows; press it again to return to the normal size.
	- [[My Note]]
		- Pair it with [[nvim/Plugin/snacks.nvim/Picker/Keyshort/Toggle-the-Preview]] when paths are still cut off: maximize for width, hide the preview to give the list all of it.
	- ## Source
		- [snacks.nvim `lua/snacks/picker/config/defaults.lua`](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/picker/config/defaults.lua#L243) binds `<a-m>` ([[⌥]] + [[Key/M]]) to `toggle_maximize` with `mode = { "i", "n" }` in the input window, and the same key in the [list window](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/picker/config/defaults.lua#L298), as of commit `f0b53692` (2026-12-24).
