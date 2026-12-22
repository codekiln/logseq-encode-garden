logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/What is the keyshort to see the error log after a notification message disappears?]], [[LazyVim/Tutorial/Search-for-a-Phrase-Across-Files/Q/Why-does-cd-pages-show-a-Messages-notification-but-pwd-shows-nothing-visible]]
- # How can I see recent messages in LazyVim without the path getting cut off, like with `:pwd`?
	- ## [[My Answer]]
		- use `<leader>snh` which is [[nvim/Plugin/snacks.nvim]]'s "Noice History"
	- ## [[AI Answer]]
		- [[Answer/Official]] from [LazyVim Keymaps](https://www.lazyvim.org/keymaps)
		- **Short answer:** use `<leader>snh` — [[nvim/Plugin/noice.nvim]]'s "Noice History" — which opens the full plain-text message log in a normal buffer instead of a width-limited popup, so a long `:pwd` path is never truncated.
		- codekiln's LazyVim setup runs [[nvim/Plugin/noice.nvim]] and [[nvim/Plugin/snacks.nvim]] with no local overrides (`chezmoi/dot_config/nvim/lua/plugins/` only customizes `marksman.lua`, `extras.lua`, `colorscheme.lua`), so LazyVim's [stock keymaps](https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/plugins/ui.lua) apply as shipped: `<leader>snl` last message, `<leader>snh` full history, `<leader>sna` all messages, `<leader>snd` dismiss all.
		- `<leader>n` ([[nvim/Plugin/snacks.nvim/Notifier]] "Notification History") works too for `:pwd` specifically, since [[nvim/Plugin/noice.nvim]] routes plain `msg_show` messages through the same `{ "snacks", "notify" }` backend as other notifications — its history/[[nvim/Plugin/snacks.nvim/Picker]] view isn't clipped to the small popup's width either.
		- `<leader>snt` ("Noice Picker") is labeled Telescope/FzfLua in LazyVim, but [[nvim/Plugin/noice.nvim]]'s `pick` command opens a snacks picker when the snacks picker is on, as it is here, so it searches the same history. Corrected [[2026-12-21 Mon]]; see [[LazyVim/Q/How-do-I-see-the-message-log]].
		- The `<leader>s` popup lists `n` (+noice) last, below the fold. [[nvim/Plugin/which-key.nvim]] sorts groups after single keys (`sort = { "local", "order", "group", ... }`), so `n` comes after `"` and `/`. In a 90×42 pane the popup cuts off before `n`; press `Ctrl-d` in the popup to scroll to it, or type `<leader>snt` straight through, since the map is there whether or not the popup shows it.
