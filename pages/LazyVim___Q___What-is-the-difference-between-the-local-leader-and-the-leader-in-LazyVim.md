logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[vim/Q/What is the difference between the leader key and the local leader key?]], [[tmux/Prefix]]

- # What is the difference between the local leader and the leader in [[LazyVim]]?
	- Is the local leader a [[vim]], [[nvim]] or LazyVim thing? Does [[tmux]] have one? Do other programs with a leader key have one? What general principle is behind it?
	- This came up in [logseq-gardener#1137 Plugin keys under a Space local leader sit on LazyVim's leader groups](https://github.com/codekiln/logseq-gardener/issues/1137): my dotfiles set the local leader to Space, the same key as the leader.
- ## [[AI Answer]]
	- **Short answer:** The leader (`<leader>`) starts your own commands, which work in every buffer. The local leader (`<localleader>`) starts commands that belong to one buffer, usually one file type, and filetype plugins define them. LazyVim makes the leader Space and the local leader `\`. Both come from Vim 6.0 (2001), not from Neovim or LazyVim. tmux has a second prefix but no per-program one. Emacs, Spacemacs and Doom Emacs have a per-major-mode prefix; Helix, Zellij and VSCodeVim don't. The principle is namespacing: the user's commands and the current file type's commands each get their own part of the keyboard, so neither overwrites the other.
	- Checked on 2026-12-16 against Neovim 0.13.0's help, LazyVim at `855de226`, tmux 3.8a's man page, and each project's docs linked below.
	- ## Leader and local leader in LazyVim
		- LazyVim sets both keys in [LazyVim/lua/lazyvim/config/options.lua:2-3 at 855de226](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/config/options.lua#L2-L3): `vim.g.mapleader = " "` and `vim.g.maplocalleader = "\\"`.
		- LazyVim uses `<leader>` for nearly all of its own keys: `<leader>f` files, `<leader>g` git, `<leader>a` AI and so on. It uses `<localleader>` only for keys tied to one file type:
			- `<localleader>r` runs the current Lua file, only in Lua buffers: [LazyVim/lua/lazyvim/config/keymaps.lua:215](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/config/keymaps.lua#L215).
			- The Octo extra puts its GitHub groups under it, only in `octo` buffers: `<localleader>a` assignee, `<localleader>c` comment, `<localleader>p` pull request. See [LazyVim/lua/lazyvim/plugins/extras/util/octo.lua:35-42](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/plugins/extras/util/octo.lua#L35-L42).
		- My dotfiles set `vim.g.maplocalleader = " "` in [dotfiles/chezmoi/dot_config/nvim/lua/config/options.lua:12 at b81403d](https://github.com/codekiln/dotfiles/blob/b81403d/chezmoi/dot_config/nvim/lua/config/options.lua#L12), added in dotfiles `218e192` on 2026-06-05, a commit an AI agent co-authored; I never asked for the setting ([codekiln/dotfiles#542 · Correct the claim that codekiln chose Space as Neovim's local leader](https://github.com/codekiln/dotfiles/issues/542)). With both on Space, Octo's `<localleader>a` becomes `<Space>a` and lands on LazyVim's `<leader>a` AI group in Octo buffers. Issue #1137 above is the same clash for logseq-gardener's plugin. [codekiln/dotfiles#545 · Converge the Neovim config on LazyVim's defaults, together with lsg's plugin](https://github.com/codekiln/dotfiles/issues/545) removes the setting, so the local leader returns to LazyVim's `\`.
		- [[LV4AD]] covers only the leader, and never mentions the local leader. Ch 5 says: "`<leader>` is an old Vim concept that allows you to configure which key is used as the prefix for custom keybindings." ([Chapter 5](https://lazyvim-ambitious-devs.phillips.codes/course/chapter-5/))
	- ## Vim, Neovim or LazyVim?
		- Vim. `<Leader>` and `<LocalLeader>` both arrived in Vim 6.0, released in 2001. The same release added filetype plugins, and the release notes list the two keys under that heading: "This is to be used for mappings local to a buffer." ([vim/vim runtime/doc/version6.txt:849-852, under `new-filetype-plugins`](https://github.com/vim/vim/blob/3db023a9e9228e86727348010959108cbf2dc9f7/runtime/doc/version6.txt#L849-L852))
		- Neovim inherited both unchanged. `:help maplocalleader` says which one a plugin should use: "In a global plugin <Leader> should be used and in a filetype plugin <LocalLeader>." ([Neovim `:help maplocalleader`](https://neovim.io/doc/user/map.html#maplocalleader))
		- That help page goes on to say the two can be the same key, but if they differ, there is "a smaller chance of mappings from global plugins to clash with mappings for filetype plugins."
		- LazyVim only chooses the values. Vim's default for both is `\`; LazyVim changes the leader alone.
	- ## tmux
		- tmux's prefix, `C-b` by default, works like a leader: every tmux command starts with it.
		- tmux has a second prefix, `prefix2`, but it is a second global key, not a per-program one: "Set a secondary key accepted as a prefix key." ([tmux(1) `prefix2`](https://man.openbsd.org/tmux.1#prefix2))
		- With key tables (`bind-key -T` and `switch-client -T`) you can chain more prefixes, and the `key-table` session option changes the default table for one session. tmux doesn't know which program runs in a pane, though, so nothing switches keys by context the way a file type does in Vim. Copy mode has its own key table, but that belongs to tmux's own mode, not to a program.
	- ## Other programs with a leader key
		- | Program | Leader for your commands | Second prefix for the current context |
		  |---------|--------------------------|----------------------------------------|
		  | Vim and Neovim | `mapleader`, default `\` | `maplocalleader`, for one buffer or file type |
		  | GNU Emacs | `C-c` followed by a letter, kept for users | `C-c` followed by a control key, a digit or `{ } < > : ;`, kept for major modes; `C-c` followed by other punctuation, for minor modes |
		  | Spacemacs | `SPC` | `SPC m`, shortened to `,` |
		  | Doom Emacs | `SPC`, or `M-SPC` without Evil | `SPC m`, or `M-SPC m` |
		  | Kakoune | user mode, `<space>` | no second prefix: `map buffer user` in a filetype hook gives the same prefix keys for one buffer |
		  | Helix | Space mode | none: key remaps are global, with no per-language keymap |
		  | Zellij | `Ctrl` mode keys, or `Ctrl g` then a letter in the unlock-first preset | none: modes are global, and like tmux it doesn't know what runs in a pane |
		  | VSCodeVim | `vim.leader` | none: no local leader setting |
		  | tmux | `prefix`, default `C-b`, plus `prefix2` | none |
		- Emacs sets out these rules most clearly. Its key binding conventions reserve ranges of `C-c` by who may bind them: "Sequences consisting of C-c followed by a control character or a digit are reserved for major modes." ([GNU Emacs Lisp Reference Manual, Key Binding Conventions](https://www.gnu.org/software/emacs/manual/html_node/elisp/Key-Binding-Conventions.html))
		- Spacemacs: "Key bindings specific to the current major mode start with SPC m." ([Spacemacs documentation, Major Mode leader key](https://github.com/syl20bnr/spacemacs/blob/develop/doc/DOCUMENTATION.org#major-mode-leader-key))
		- Doom Emacs uses Vim's name for it: `doom-localleader-key` is "The localleader prefix key, for major-mode specific commands." ([doomemacs modules/doom/compat/+keybinds.el:22 at 49213b43](https://github.com/doomemacs/doomemacs/blob/49213b43777c7bda1f59741aed40e55a6484d2c7/modules/doom/compat/+keybinds.el#L22))
		- Kakoune's user mode is empty by default, "the opportunity to store custom mappings with no risk to shadow builtin ones." ([Kakoune doc/pages/modes.asciidoc, User mode](https://github.com/mawww/kakoune/blob/master/doc/pages/modes.asciidoc#user-mode)) Instead of a second prefix, a mapping has a scope (`global`, `buffer` or `window`), and the narrower scope wins.
		- Helix documents only Space mode and global remapping ([Helix keymap, Space mode](https://docs.helix-editor.com/keymap.html#space-mode); [Helix remapping](https://docs.helix-editor.com/remapping.html)). VSCodeVim's README documents `vim.leader` and no local leader ([VSCodeVim README](https://github.com/VSCodeVim/Vim/blob/master/README.md)). Zellij's presets are global ([Zellij keybinding presets](https://zellij.dev/documentation/keybinding-presets)).
		- VS Code itself gives a key a context through a `when` clause such as `editorLangId == markdown`, not through a prefix ([VS Code when clause contexts](https://code.visualstudio.com/api/references/when-clause-contexts)).
	- ## The general principle
		- It is namespacing, the same idea as packages or modules in a programming language. One keyboard is shared by several owners: you, the editor, and whatever file type or major mode is active. Giving each owner its own prefix means a binding from one owner can't overwrite another's.
		- The local part is also scoped, like a local variable: `<localleader>r` exists only in Lua buffers, just as a variable declared in a function exists only inside it.
		- Programs do this in two ways:
			- A separate prefix for the context: Vim's local leader, Emacs's major-mode `C-c` ranges, `SPC m` in Spacemacs and Doom. The two namespaces never overlap.
			- The same prefix with a narrower scope: Kakoune's `buffer` scope, VS Code's `when` clauses, Vim's `<buffer>` mappings. The local binding wins inside its context and shadows the global one there.
		- Setting the local leader to the leader, as my dotfiles do, turns the first way into the second. The namespaces then overlap, and a file type's `<localleader>a` hides `<leader>a` in its buffers. That is what #1137 reports.
