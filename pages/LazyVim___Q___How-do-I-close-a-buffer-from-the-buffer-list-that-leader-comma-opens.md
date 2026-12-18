logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/What is the difference between <leader>fb and <leader>fB for buffers?]]

- # In [[LazyVim]], how do I close a buffer from the buffer list that `<leader>,` opens?
	- ## [[AI Answer]]
		- **Short answer:** move to the buffer and press `<C-x>` ([[Key/Control]], [[Key/X]]). That works while you're typing in the search field. From the list itself, `dd` does the same. The list refreshes and stays open, so you can close several in a row.
		- `<leader>,` opens the [[nvim/Plugin/snacks.nvim/Picker]] `buffers` source (`Snacks.picker.buffers()`), and the buffers source maps both keys to its `bufdelete` action:
			- `<C-x>` — in the input, in insert and normal mode.
			- `dd` — in the list window. To get there, press `<Esc>` in the input for normal mode, then `/` (`toggle_focus`); `i` goes back to the input.
		- **Several at once:** mark buffers with `<Tab>` (`<S-Tab>` goes back), then press `<C-x>`. The action closes every marked buffer, or the one under the cursor when none is marked.
		- **Unsaved changes:** a modified buffer asks `Save changes to "<file>"?` with Yes, No and Cancel, instead of closing silently.
		- The buffer is closed with `Snacks.bufdelete`, which keeps the window layout, the same as `<leader>bd`.
		- **Sources**, read in the installed plugins on 2026-12-18:
			- LazyVim `lua/lazyvim/plugins/extras/editor/snacks_picker.lua` maps `<leader>,` to `Snacks.picker.buffers()`.
			- snacks.nvim (commit c3c86b1f, 2026-12-11) `lua/snacks/picker/config/sources.lua`, `M.buffers`: `["<c-x>"] = { "bufdelete", mode = { "n", "i" } }` in the input and `["dd"] = "bufdelete"` in the list.
			- `lua/snacks/picker/actions.lua`, `M.bufdelete`, closes `picker:selected({ fallback = true })`, then refreshes the picker. `lua/snacks/bufdelete.lua` asks before closing a modified buffer. `lua/snacks/picker/config/defaults.lua` maps `/` to `toggle_focus` and, in the list, `i` to `focus_input`.
