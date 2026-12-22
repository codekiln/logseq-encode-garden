logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/How can I see recent messages in LazyVim without the path getting cut off, like with pwd?]], [[LazyVim/Q/What is the keyshort to see the error log after a notification message disappears?]]

- # In [[LazyVim]], how do I see the message log?
	- ## [[AI Answer]]
		- **Short answer:** `:messages` or `<leader>snh` for the message log; `<leader>n` for notification history. The first two show what Neovim printed, such as `:pwd` output and errors. `<leader>n` shows only the popups that came and went.
		- **The message log**
			- `:messages` — Neovim's own history. [[nvim/Plugin/noice.nvim]] takes it over and opens it in a split (its `view_history = "messages"` view). `messagesopt` in the dotfiles' `lua/config/options.lua` keeps `history:500`.
			- `<leader>snh` — "Noice History", `:Noice history`. A split of notifications, errors, warnings, plain messages and LSP messages.
			- `<leader>sna` — "Noice All", every message [[nvim/Plugin/noice.nvim]] has seen. `<leader>snl` — "Noice Last Message", in a popup.
			- `<leader>snt` — "Noice Picker". LazyVim labels it Telescope/FzfLua, but [[nvim/Plugin/noice.nvim]]'s `pick` command opens a [[nvim/Plugin/snacks.nvim/Picker]] when the snacks picker is on, as it is here. Use it to search the log.
		- **Notification history**
			- `<leader>n` — "Notification History". With the snacks picker on, it runs `Snacks.picker.notifications()`, a searchable list of [[nvim/Plugin/snacks.nvim/Notifier]] popups. `<leader>un` dismisses the popups on screen.
		- **Checked** against the installed source, not memory: LazyVim `855de22` binds `<leader>sn*` in `lua/lazyvim/plugins/ui.lua` L227–233 and `<leader>n` at L286–292; noice.nvim `7bfd942` defines `history`, `all`, `last` and `pick` in `lua/noice/config/init.lua` and `lua/noice/commands.lua`. A headless Neovim on codekiln's config reported each key's description above and `Snacks.config.picker.enabled = true`. No local plugin file overrides these keys.
