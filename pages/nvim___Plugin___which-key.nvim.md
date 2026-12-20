logseq-entity:: [[Logseq/Entity/Software/Plugin]]
created-by:: [[Person/Folke Lemaitre]]

- # [which-key.nvim](https://github.com/folke/which-key.nvim)
	- Shows a popup of available keybindings as you type a key sequence (e.g. after `<leader>` or `<C-w>`), grouped by prefix. [[LazyVim]] uses it to surface its keymaps.
	- [[nvim/Plugin/which-key.nvim/Hydra Mode]] — keeps a group's popup open across repeated presses instead of closing after one key.
	- [[LazyVim]] uses the `helix` preset, which caps the popup at 60 columns; codekiln's config raises the cap to 90% of the screen so long descriptions fit. `<c-d>` and `<c-u>` scroll a long popup, and `<BS>` goes back one key.
	- ## Questions
		- [[LazyVim/Q/How-do-I-see-the-full-description-of-a-truncated-keymap]]
