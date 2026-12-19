logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[nvim/Plugin/snacks.nvim/UI/Keymaps-Picker]]

- # Does the window that [[LazyVim]] opens with `<leader>sk` have a name?
	- Asked [[2026-12-19 Sat]] after searching that window for a key, while moving a block in [[lsg]].
	- ## [[AI Answer]]
		- **Short answer:** it is the **Keymaps picker**: the `keymaps` source of the [[nvim/Plugin/snacks.nvim/Picker]]. The garden models it as [[nvim/Plugin/snacks.nvim/UI/Keymaps-Picker]].
		- **Where each name comes from**, read from the installed LazyVim 16.0.3 and snacks.nvim at the commits linked below:
			- LazyVim maps `<leader>sk` to `Snacks.picker.keymaps()` with the description `Keymaps`, which [[nvim/Plugin/which-key.nvim]] shows under the `<leader>s` search group. [snacks_picker.lua:103](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/plugins/extras/editor/snacks_picker.lua#L103)
			- snacks.nvim names the source `keymaps` and builds the window title from the source name, capitalized: **Keymaps**. [sources.lua:573](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/config/sources.lua#L573), [picker.lua:129](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/core/picker.lua#L129)
			- Its parts are the **input**, **list** and **preview** windows of the picker's `default` layout. [layouts.lua:5](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/config/layouts.lua#L5)
		- This LazyVim enables no picker extra, so LazyVim's default picker, snacks, backs `<leader>sk`. With the Telescope or fzf-lua extra, the same key opens that plugin's keymaps picker under the description `Key Maps`.
