logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Logseq/Entity/Keyshort]]

- # Is there any quick way to copy a reference to a keyboard shortcut from the [[nvim/Plugin/snacks.nvim/UI/Keymaps-Picker]], with both the shortcut and its name?
	- Asked [[2026-12-20 Sun]] in [[LazyVim/Log/26/12/20-Sun]], after searching `markdown preview` in `<leader>sk` and getting the row `n <Space>cp buf:142 callback Markdown Preview`.
	- ## [[AI Answer]]
		- **Short answer:** now there is. Press `<c-y>` ([[⌃]] + Y) in the picker's input, or `y` in its list, and the clipboard holds `` `<leader>cp` Markdown Preview ``. Stock snacks.nvim has no such key. [codekiln/dotfiles#818](https://github.com/codekiln/dotfiles/pull/818) "Copy a key and its description from the keymaps picker" added it to codekiln's LazyVim config, for [codekiln/dotfiles#816](https://github.com/codekiln/dotfiles/issues/816).
		- **Why stock snacks.nvim can't do it** — snacks' generic `yank` action copies `item[field] or item.data or item.text` ([snacks.nvim `lua/snacks/picker/actions.lua` lines 581–594](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/actions.lua#L581-L594)). For a keymap, `item.text` is the key, mode, rhs, description and the callback's source file run together, and no field holds the key and description alone ([`lua/snacks/picker/source/vim.lua` lines 216–266](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/source/vim.lua#L216-L266)). The `keymaps` source binds only `<a-g>` and `<a-b>` ([`lua/snacks/picker/config/sources.lua` lines 573–608](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/config/sources.lua#L573-L608)).
		- **What the new key copies**
			- The key in backticks, then its description: `` `<leader>cp` Markdown Preview ``.
			- A leader key is written `<leader>` and a local leader key `<localleader>`, as LazyVim's docs write them, rather than the `<Space>` and `\` the picker shows.
			- A key outside Normal mode names its mode: `` `<M-j>` Move blocks down (Visual mode) ``.
			- With several rows selected with `Tab`, it copies one line per row.
			- It writes the `+` and `"` registers, so `p` in Neovim and paste in other apps both work.
		- **A good reference in the garden**
			- Inline, in a note or a log: the copied form as it is, `` `<leader>cp` Markdown Preview ``. That matches how pages here name a Neovim key, such as `<leader>sk` on [[nvim/Plugin/snacks.nvim/UI/Keymaps-Picker]].
			- On a Keyshort page, [[Logseq/Entity/Keyshort]]'s binding notation adds a link to each key's Key page after the binding: `<leader>cp` ([[Key/Space]], [[Key/C]], P). A key whose Key page doesn't exist yet, P here, stays plain text. That step needs to know which Key pages exist, so the copy key leaves it to writing.
		- **The config** is `chezmoi/dot_config/nvim/lua/plugins/snacks-keymaps.lua` in [codekiln/dotfiles](https://github.com/codekiln/dotfiles), which adds a `yank_keymap` action to snacks' `picker.sources.keymaps` options and binds it in `win.input.keys` and `win.list.keys`. It is live after the next `tend-dotfiles` run applies the config and Neovim restarts.
