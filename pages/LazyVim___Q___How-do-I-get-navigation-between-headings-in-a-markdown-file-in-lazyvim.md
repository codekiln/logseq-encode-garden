logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/What are Telescope, fzf-lua, and aerial.nvim for symbol search, and how do they compare with Trouble.nvim?]]

- # How do I get navigation between headings in a markdown file in [[LazyVim]]?
	- Asked [[2026-12-18 Fri]]. Read from [[Neovim]] 0.13.0's runtime, [[LazyVim]] 16.0.3's source and my own config in [[My/Repo/GitHub/codekiln/dotfiles]], then checked in a headless Neovim with that config on a plain Markdown file and on a page of this garden.
	- ## [[AI Answer]]
		- **Short answer:** three ways, and which ones work depends on whether the file is in a Logseq garden.
			- `]]` and `[[` jump to the next or previous heading, but only outside a Logseq garden.
			- `gO` opens an outline of every heading in a location list; press `Enter` on one to jump to it. It works everywhere.
			- `<leader>ss` opens a picker of the headings from the language server; type to filter, `Enter` to jump. It works everywhere once the server has started.
		- **`]]` and `[[`** — next and previous heading
			- Neovim's own Markdown filetype plugin maps them, using [[Tree-Sitter]] to find each heading ([runtime/ftplugin/markdown.lua at v0.13.0](https://github.com/neovim/neovim/blob/v0.13.0/runtime/ftplugin/markdown.lua)).
			- In a Logseq garden they jump between references to the word under the cursor instead. LazyVim maps `]]` and `[[` to `Snacks.words.jump` ("Next Reference") whenever the buffer's language server supports document highlights ([lua/lazyvim/plugins/lsp/init.lua lines 94–97 at 855de22](https://github.com/LazyVim/LazyVim/blob/855de226/lua/lazyvim/plugins/lsp/init.lua#L94-L97)). In a garden, my config starts `lsg lsp` from [[Person/codekiln/GitHub/logseq-gardener]] in place of Marksman (`chezmoi/dot_config/nvim/lua/plugins/marksman.lua`), and `lsg lsp` supports document highlights while Marksman does not. Observed: on `README.md` in my dotfiles, `]]` is "Jump to next section"; on `pages/Logseq___Entity___Question.md` here it is "Next Reference".
			- Neovim's heading jump still finds the `- # Heading` blocks of a Logseq page: run `:lua require('vim.treesitter._headings').jump({ count = 1 })`. That module's name starts with an underscore, so Neovim may change it without notice.
		- **`gO`** — outline of the buffer
			- Set by the same Neovim filetype plugin ("Show an Outline of the current buffer"), and nothing in LazyVim replaces it. It lists the headings indented by level, Logseq's nested `- ## Heading` blocks included.
		- **`<leader>ss`** — LSP Symbols picker
			- LazyVim's snacks picker maps it to `Snacks.picker.lsp_symbols` for any server that offers document symbols ([lua/lazyvim/plugins/extras/editor/snacks_picker.lua line 151 at 855de22](https://github.com/LazyVim/LazyVim/blob/855de226/lua/lazyvim/plugins/extras/editor/snacks_picker.lua#L151)). LazyVim's kind filter is off for Markdown (`markdown = false` in `lua/lazyvim/config/init.lua`), so every symbol shows.
			- With Marksman, the symbols are the headings, nested by level. With `lsg lsp` in a garden, they are the headings and every block under them, so type part of a heading to narrow the list.
			- Marksman takes a few seconds to start on a large repository; until it does, `<leader>ss` isn't mapped in that buffer.
