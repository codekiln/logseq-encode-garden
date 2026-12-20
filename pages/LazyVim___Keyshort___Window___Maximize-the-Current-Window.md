logseq-entity:: [[Logseq/Entity/Keyshort]], [[Logseq/Entity/Card]]

- [[Keyshort]] [[LazyVim]] [[LazyVim/Keyshort]] [[LazyVim/Keyshort/Window]]
	- **Maximize the current window over the whole screen, and back (snacks.nvim zoom)** [[Card]]
		- Shortcut: `<leader>wm` ([[Key/Space]], [[Key/W]], [[Key/M]])
			- [[Mnemonic]]: **w**indow, **m**aximize.
		- Shortcut: `<leader>uZ` ([[Key/Space]], U, [[⇧]] + Z)
			- [[Mnemonic]]: the capital of `<leader>uz`, Zen at full size.
		- Description: Opens the current window in [[nvim/Plugin/snacks.nvim/Zen/Zoom]], a float that covers the whole Neovim screen with the statusline still showing. The same key closes it and the split layout comes back.
	- [[My Note]]
		- LazyVim v16.0.3 maps both with `Snacks.toggle.zoom():map("<leader>wm"):map("<leader>uZ")`; `:nmap` shows each as "Toggle Zoom Mode".
		- Not the same as [[tmux/Pane/Zoom]] (`C-b z`), which maximizes the whole tmux pane Neovim runs in.
