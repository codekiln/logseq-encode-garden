logseq-entity:: [[Logseq/Entity/UI/Area]]
up:: [[nvim/Plugin/snacks.nvim/UI]]

- # Buffers picker
	- The floating [[nvim/Plugin/snacks.nvim/Picker]] window titled **Buffers** that [[LazyVim]] opens with `<leader>,` or `<leader>fb`. It lists the open [[vim/Buffer]]s, most recently used first, searchable by file name.
	- Opened by the `buffers` picker source. `<leader>fB`, described as `Buffers (all)`, opens the same picker with unlisted and `nofile` buffers added; [[LazyVim/Q/What is the difference between <leader>fb and <leader>fB for buffers?]] explains the difference, and [[LazyVim/Keyshort/Buffer]] carries the cards.
	- ## Areas
		- The picker's `default` layout arranges three windows; a window narrower than 120 columns switches to the `vertical` layout, which stacks the preview below.
		- ~~~text
		  +-- Buffers ---------------------+-- preview ------------------+
		  | > search text             3/3  | text of the selected buffer |
		  +--------------------------------+ at its last cursor position |
		  |  4 %a pages/c.md               |                             |
		  |  3 #h pages/b.md               |                             |
		  |  1  h pages/a.md               |                             |
		  +--------------------------------+-----------------------------+
		  ~~~
		- ### Input
			- One line at the top of the left box, buffer filetype `snacks_picker_input`. Typing here fuzzy-matches the buffer number, file name, filetype and buftype. The count of matches sits at its right edge.
		- ### List
			- The results under the input, buffer filetype `snacks_picker_list`. Each row shows the buffer number, its flags, the file name, and `[buftype]` for a special buffer such as a terminal.
			- The flags are the ones `:ls` prints: `%` the current buffer, `#` the alternate buffer, `a` shown in a window, `h` loaded but hidden, `=` read-only, `+` modified.
			- The current buffer is listed and sits first, with the cursor on it; the alternate buffer is second.
		- ### Preview
			- The right box, buffer filetype `snacks_picker_preview`. It shows the selected buffer's text at the line its cursor was last on.
	- ## Controls
		- `Enter` closes the picker and shows the selected buffer in the current window. `<c-s>` opens it in a horizontal split, `<c-v>` in a vertical split, and `<c-t>` in a new tabpage.
		- `<c-x>` in the input, or `dd` in the list, closes the selected buffer and keeps the picker open: [[LazyVim/Q/How-do-I-close-a-buffer-from-the-buffer-list-that-leader-comma-opens]]. `<Tab>` marks several first.
		- `?` lists the picker's other keys.
	- ## Source
		- [snacks.nvim `lua/snacks/picker/config/sources.lua` lines 22–37](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/config/sources.lua#L22-L37), the `buffers` source: its finder, format, defaults and the `<c-x>` and `dd` keys.
		- [snacks.nvim `lua/snacks/picker/source/buffers.lua`](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/source/buffers.lua), the finder: which buffers it keeps, the `%#ah=+` flags, and the sort by last use.
		- [snacks.nvim `lua/snacks/picker/format.lua` line 645](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/format.lua#L645), the `buffer` row format.
		- [snacks.nvim `lua/snacks/picker/config/defaults.lua` lines 231–271](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/config/defaults.lua#L231-L271), the input keys shared by every picker, among them `<CR>`, `<Tab>`, `<c-s>`, `<c-v>`, `<c-t>` and `?`.
		- [LazyVim `lua/lazyvim/plugins/extras/editor/snacks_picker.lua` lines 59–66](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/plugins/extras/editor/snacks_picker.lua#L59-L66), the `<leader>,`, `<leader>fb` and `<leader>fB` mappings.
		- The row order and starting cursor were observed in NVIM v0.13.0 on 2026-12-20, after opening three files in turn.
