logseq-entity:: [[Logseq/Entity/UI/Area]]
up:: [[nvim/Plugin/snacks.nvim/UI]]

- # Keymaps picker
	- The floating [[nvim/Plugin/snacks.nvim/Picker]] window titled **Keymaps** that [[LazyVim]] opens with `<leader>sk`. It lists every active key mapping, searchable by key or description.
	- Opened by the `keymaps` picker source; LazyVim's description for `<leader>sk` is `Keymaps`, and [[LazyVim/Keyshort/Search]] carries its card.
	- ## Areas
		- The picker's `default` layout arranges three windows; a window narrower than 120 columns switches to the `vertical` layout, which stacks the preview below.
		- ~~~text
		  +-- Keymaps ---------------------+-- preview ------------------+
		  | > search text           12/340 | source of the selected      |
		  +--------------------------------+ mapping                     |
		  | n gx      Opens filepath or URI|                             |
		  | x gx      ...                  |                             |
		  +--------------------------------+-----------------------------+
		  ~~~
		- ### Input
			- One line at the top of the left box, buffer filetype `snacks_picker_input`. Typing here fuzzy-matches the key and its description. The count of matches sits at its right edge.
		- ### List
			- The results under the input, buffer filetype `snacks_picker_list`. Each row shows a [[nvim/Plugin/which-key.nvim]] icon, the mode letter, the key sequence, a nowait mark, `buf:N` for a buffer-local mapping, what the mapping runs (`callback` for a Lua function), and its description.
		- ### Preview
			- The right box, titled with the previewed file, buffer filetype `snacks_picker_preview`. It shows the source file and line where the selected mapping was defined.
	- ## Controls
		- `Enter` closes the picker and presses the selected key sequence.
		- `<a-g>` toggles global keymaps, and `<a-b>` toggles buffer keymaps.
		- `?` in normal mode lists the picker's other keys.
		- `<a-m>` maximizes the picker to the full screen, and `<a-p>` hides or shows the preview. In the list, `zL` and `zH` scroll a long description sideways.
		- codekiln's config opens this picker in the `vertical` layout at 90% of the screen, with the preview under the list, so long descriptions fit. snacks.nvim's own default puts the preview beside the list at 120 columns or wider.
		- `<c-y>` in the input, or `y` in the list, copies the selected key and its description, such as `` `<leader>cp` Markdown Preview ``. This key comes from codekiln's LazyVim config, not snacks.nvim.
	- ## Questions
		- [[LazyVim/Q/Is-there-a-quick-way-to-copy-a-reference-to-a-keyboard-shortcut-from-the-Keymaps-picker]]
		- [[lsg/Q/Is-there-a-way-to-scope-the-Keymaps-picker-to-just-the-keymaps-for-lsg]]
		- [[LazyVim/Q/Why-doesnt-the-keymaps-picker-find-the-fold-commands]]
		- [[LazyVim/Q/Does-the-window-that-leader-sk-opens-have-a-name]]
		- [[LazyVim/Q/How-do-I-see-the-full-description-of-a-truncated-keymap]]
	- ## Source
		- [snacks.nvim `lua/snacks/picker/config/sources.lua` lines 568–608](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/config/sources.lua#L568-L608), the `keymaps` source: its finder, format, preview, modes and toggle keys.
		- [snacks.nvim `lua/snacks/picker/config/layouts.lua` lines 5–20](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/config/layouts.lua#L5-L20), the `default` layout with its `input`, `list` and `preview` windows.
		- [snacks.nvim `lua/snacks/picker/format.lua` line 477](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/format.lua#L477), the `keymap` row format.
		- [LazyVim `lua/lazyvim/plugins/extras/editor/snacks_picker.lua` line 103](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/plugins/extras/editor/snacks_picker.lua#L103), the `<leader>sk` mapping.
