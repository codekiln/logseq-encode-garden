logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[vim/Keyshort/Fold]]

- # Why doesn't the [[LazyVim]] keymaps picker find the fold commands?
	- Asked [[2026-12-14 Mon]] after typing `fold` into the keymaps picker (`<Space>sk`) and getting Format Injected Langs, Toggle Auto Format and Scroll Forward instead of `za` or `zc`.
	- ## [[AI Answer]]
		- **Short answer:** the picker lists key mappings, and the fold commands are not mappings. `za`, `zo`, `zc`, `zR` and `zM` are commands built into Vim itself, so nothing registers them as a keymap with a description. With no real match, the fuzzy matcher shows entries whose letters f, o, l, d appear in order anywhere: **F**ormat Inject**e**d **L**angs **d**…
		- **Why** — the snacks.nvim keymaps source reads `vim.api.nvim_get_keymap()` and `nvim_buf_get_keymap()`, which return only mappings that Neovim, LazyVim or a plugin defined. Built-in normal-mode commands live in Vim's command table, documented under `:help fold-commands`, not in any keymap list.
		- **Where to find them instead**
			- Press `z` in normal mode and wait: [[nvim/Plugin/which-key.nvim]]'s popup lists every `z` command with a description, the fold commands among them ("Toggle fold under cursor", "Close all folds" and so on). That list comes from which-key's built-in presets, not from mappings, which is why it has what the picker lacks.
			- `<Space>sh` searches help tags: `fold-commands` lists them all.
			- The garden's cards: [[vim/Keyshort/Fold]].
		- **Getting exact matches in the picker** — start the query with a single quote, `'fold`, to match the word itself rather than scattered letters. For built-in commands it still finds nothing, but it stops the misleading results.
