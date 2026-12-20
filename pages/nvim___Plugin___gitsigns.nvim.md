logseq-entity:: [[Logseq/Entity/Software/Plugin]]
see-also:: [[LazyVim/Keyshort/Git]]

- # [gitsigns.nvim](https://github.com/lewis6991/gitsigns.nvim)
	- An [[nvim]] plugin that compares each buffer with the file's version in the Git index and marks added, changed and deleted lines in the [[nvim/Option/signcolumn]]. Lines already staged keep a dimmer mark.
	- [[LazyVim]] installs it in its core plugins, draws its marks as thin bars, and binds hunk keys under `<leader>gh` and `]h` / `[h`. The statusline's `+ ~ -` counts come from its `b:gitsigns_status_dict`.
	- `:Gitsigns change_base HEAD` compares with the last commit instead; `:Gitsigns reset_base` goes back to the index.
	- What each mark means, what it compares against, and experiments that show it: [[LazyVim/Q/What-are-the-blue-and-green-bars-and-red-marks-beside-the-line-numbers]]
