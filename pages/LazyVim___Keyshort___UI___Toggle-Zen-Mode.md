logseq-entity:: [[Logseq/Entity/Keyshort]], [[Logseq/Entity/Card]]

- [[Keyshort]] [[LazyVim]] [[LazyVim/Keyshort]] [[LazyVim/Keyshort/UI]]
	- **Toggle Zen mode, a centered writing column** [[Card]]
		- Shortcut: `<leader>uz` ([[Key/Space]], U, Z)
		- [[Mnemonic]]: **u**ser interface, **z**en.
		- Description: Opens the current buffer in [[nvim/Plugin/snacks.nvim/Zen]]'s centered float, 100 columns wide in my config, with the rest of the screen dimmed and the statusline hidden. Press it again to close.
	- [[My Note]]
		- LazyVim v16.0.3 maps it with `Snacks.toggle.zen():map("<leader>uz")`; `:nmap <leader>uz` shows `<Space>uz` "Toggle Zen Mode".
		- For the whole monitor: [[LazyVim/How-To/Write-in-Focus-Mode-on-a-Wide-Monitor]].
