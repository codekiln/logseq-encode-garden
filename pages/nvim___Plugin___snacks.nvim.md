logseq-entity:: [[Logseq/Entity/Software/Plugin]]
created-by:: [[Person/Folke Lemaitre]]

- # [snacks.nvim](https://github.com/folke/snacks.nvim)
	- ## Key features
		- [[nvim/Plugin/snacks.nvim/Picker]] — a fuzzy finder over files, buffers, grep, LSP results, keymaps, and more; stands in for [[Telescope]] or fzf-lua. [[LazyVim]] falls back to this picker when neither of those extras is enabled.
		- [[nvim/Plugin/snacks.nvim/Notifier]] — replaces `nvim-notify` for UI notifications.
		- [[nvim/Plugin/snacks.nvim/Dashboard]] — configurable start screen shown on launch.
		- Other modules, each toggleable independently: [[nvim/Plugin/snacks.nvim/Indent]], [[nvim/Plugin/snacks.nvim/Zen]], [[nvim/Plugin/snacks.nvim/Scratch]], [[nvim/Plugin/snacks.nvim/Terminal]], [[nvim/Plugin/snacks.nvim/Git Browse]], and more.
	- ## My Setup
		- Every module below is switched on (or off) by [[LazyVim]]'s own default plugin spec. Two `snacks.nvim` overrides in my dotfiles change modules without switching any on or off: `plugins/snacks-zen.lua` sets [[nvim/Plugin/snacks.nvim/Zen]]'s width and window options ([codekiln/dotfiles#835](https://github.com/codekiln/dotfiles/pull/835)), and `plugins/snacks-keymaps.lua` adds a copy action to [[nvim/Plugin/snacks.nvim/UI/Keymaps-Picker]].
		- ### Enabled
			- [[nvim/Plugin/snacks.nvim/Picker]], [[nvim/Plugin/snacks.nvim/Notifier]], [[nvim/Plugin/snacks.nvim/Dashboard]], [[nvim/Plugin/snacks.nvim/Indent]], [[nvim/Plugin/snacks.nvim/Zen]], [[nvim/Plugin/snacks.nvim/Scratch]], [[nvim/Plugin/snacks.nvim/Terminal]], [[nvim/Plugin/snacks.nvim/Git Browse]], [[nvim/Plugin/snacks.nvim/Explorer]], [[nvim/Plugin/snacks.nvim/Words]]
			- Also wired up, with no page of their own yet: bufdelete, toggle (the `<leader>u*` UI toggles), rename (rename-on-file-rename), scope, scroll, input, bigfile, quickfile, animate, dim, debug, and profiler.
		- ### Not enabled
			- [Statuscolumn](https://github.com/folke/snacks.nvim/blob/main/docs/statuscolumn.md) — explicitly turned off; [[LazyVim]] sets the statuscolumn itself instead.
			- [GitHub](https://github.com/folke/snacks.nvim/blob/main/docs/gh.md) — issue/PR browser; nothing in my config wires it up.
			- [Image](https://github.com/folke/snacks.nvim/blob/main/docs/image.md) — inline image/markdown preview; likewise unused.