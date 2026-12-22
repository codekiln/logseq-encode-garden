logseq-entity:: [[Logseq/Entity/Software/Plugin]]
created-by:: [[Person/Folke Lemaitre]]
see-also:: [[nvim/Plugin/snacks.nvim/Notifier]]

- # [noice.nvim](https://github.com/folke/noice.nvim)
	- Replaces [[nvim]]'s UI for messages, the cmdline and the popupmenu. Its README calls it "highly experimental", since it runs on Neovim's `vim.ui_attach` API.
	- Routes each message through filters to a view: a notification, a mini line, a popup, a split or virtual text. Command output such as `:messages` opens in a normal buffer, and there is no more-prompt.
	- The `:Noice` command opens the full message history; `:Noice last`, `:Noice all`, `:Noice dismiss` and `:Noice pick` show the last message, every message, close the views, and search the history in a picker.
	- [[LazyVim]] turns it on by default in `lua/lazyvim/plugins/ui.lua`, not as an extra. It loads on `VeryLazy` with the presets `bottom_search`, `command_palette` and `long_message_to_split`, sends write and undo messages such as `3L, 42B` to the mini view, and binds `<leader>sn*`: `<leader>snl` last message, `<leader>snh` history, `<leader>sna` all, `<leader>snd` dismiss, `<leader>snt` picker. `<S-Enter>` in the cmdline sends a command's output to a split.
	- Checked against the installed source: LazyVim `855de226`, noice.nvim `7bfd942`.
	- ## Pages that discuss it
		- [[LazyVim/Q/How-do-I-see-the-message-log]]
		- [[LazyVim/Q/How-can-I-see-recent-messages-in-LazyVim-without-the-path-getting-cut-off-like-with-pwd]]
		- [[nvim/Plugin/snacks.nvim/Picker/Q/How-can-I-scroll-right-in-a-snacks-picker-list-with-keyboard-shortcuts]]
		- [[LazyVim/Tutorial/Search-for-a-Phrase-Across-Files/Q/Why-does-cd-pages-show-a-Messages-notification-but-pwd-shows-nothing-visible]]
		- [[nvim/Q/What-is-the-Noice-user-command-in-vim-or-neovim]]
		- [[nvim/Q/How-do-I-count-how-many-times-my-visual-selection-occurs]]
		- [[nvim/Q/Why-did-Neovim-stay-alive-after-killing-the-tmux-session]]
		- [[vim/Q/How-can-I-check-whether-vim-or-neovim-will-yank-to-the-unnamedplus-system-clipboard]]
		- [[Omarchy/Plan/Memory-Stable-Agent-and-Editor-Setup]]
