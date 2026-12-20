tags:: [[Diataxis/How To]]
logseq-entity:: [[Logseq/Entity/Diataxis/How To]]
see-also:: [[LazyVim/Q/Does-LazyVim-have-a-focus-mode-for-writing-centered-at-a-readable-width]]

- # How To Write in Focus Mode on a Wide Monitor
	- ## Overview
		- Turns a wide monitor into one centered column of prose: the terminal covers the screen, the Neovim [[tmux/Pane]] covers the terminal, and [[nvim/Plugin/snacks.nvim/Zen]] centers the buffer at a readable width. Why this works and what it can't do, such as line spacing: [[LazyVim/Q/Does-LazyVim-have-a-focus-mode-for-writing-centered-at-a-readable-width]].
	- ## Prerequisites
		- [[Omarchy]], [[tmux]] and [[LazyVim]], with the file open in a Neovim pane.
		- For a 100-column width instead of snacks.nvim's 120, the `snacks-zen.lua` plugin spec from [codekiln/dotfiles#835](https://github.com/codekiln/dotfiles/pull/835); see [[nvim/Plugin/snacks.nvim/Option/zen.win.width]].
	- ## Steps
		- ### 1. Full-screen the terminal
			- Press `Super+F` ([[Omarchy/Keyshort/Window/Full-Screen]]). The terminal covers the whole monitor, bar included. To keep the bar, press `Super+Alt+F` instead.
		- ### 2. Zoom the Neovim pane in tmux
			- Focus the Neovim pane, then press `C-b z`, the [[tmux/Prefix]] then `z`. This is [[tmux/Pane/Zoom]]: the pane fills the tmux window, and any pane beside it, such as an agent, is hidden.
			- Check: the window's name in the tmux status line ends in `Z`.
		- ### 3. Open Zen
			- Press `<leader>uz` ([[LazyVim/Keyshort/UI/Toggle-Zen-Mode]]).
			- Check: the text sits in a centered column with dimmed margins, no line numbers, and no statusline. Lines wrap at word boundaries inside the column.
		- ### 4. Leave
			- Press the keys again in reverse order: `<leader>uz` closes Zen, `C-b z` brings back the hidden panes, and `Super+F` returns the terminal to its tile.
			- Moving to another Neovim window, such as the file explorer, also closes Zen.
	- ## Troubleshooting
		- **The column is too wide or too narrow.** Try a width for this session with `:lua Snacks.zen({ win = { width = 80 } })`, then set it in [[nvim/Plugin/snacks.nvim/Option/zen.win.width]].
		- **The blocks around the cursor are too dim.** Press `<leader>uD` ([[LazyVim/Keyshort/UI/Toggle]]) while in Zen to turn dimming off; it comes back the next time Zen opens.
		- **The window fills the screen but isn't centered.** That is [[nvim/Plugin/snacks.nvim/Zen/Zoom]], from `<leader>uZ` or `<leader>wm`. Press the same key to close it, then `<leader>uz`.
		- **The other pane is still visible.** Step 2 zoomed the wrong pane; press `C-b z` again, move to the Neovim pane, and repeat.
