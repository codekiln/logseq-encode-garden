logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/Why-does-the-Sidekick-Spell-Review-key-have-no-icon-in-the-keymaps-picker]]

- # How can I turn off the spell checker in Markdown files in [[LazyVim]], and default to having it off?
	- Asked [[2026-12-17 Thu]].
	- ## [[AI Answer]]
		- **Short answer:** `<leader>us` turns spelling off for the current window. To start every Markdown file with spelling off, add a `FileType` autocmd to `lua/config/autocmds.lua` in the dotfiles that sets `spell` to false.
		- **Where it comes from:** LazyVim's default autocmd group `lazyvim_wrap_spell` turns on `wrap` and `spell` for the `text`, `plaintex`, `typst`, `gitcommit` and `markdown` filetypes ([lazyvim/config/autocmds.lua](https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/config/autocmds.lua)). Checked against the installed LazyVim, commit `855de226` of 2026-12-08.
		- **For now:** `<leader>us` is LazyVim's "Toggle Spelling", set with `Snacks.toggle.option("spell")` ([lazyvim/config/keymaps.lua](https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/config/keymaps.lua)). `:setlocal nospell` does the same.
		- **Off by default, Markdown only:** this keeps soft wrap on and keeps spelling on in commit messages and plain text. Your autocmd is registered after LazyVim's, so it runs later and has the last word.
			- ~~~lua
			  vim.api.nvim_create_autocmd("FileType", {
			    pattern = { "markdown", "markdown.mdx" },
			    callback = function()
			      vim.opt_local.spell = false
			    end,
			  })
			  ~~~
			- The dotfiles' `autocmds.lua` already has a `FileType` autocmd for that pattern, which sets `vim.b.autoformat = false`. Adding the `spell` line to its callback does the same job.
		- **Off everywhere LazyVim turns it on:** [[Answer/Official]] from [LazyVim's General Settings page](https://www.lazyvim.org/configuration/general), which gives this exact example of removing a default autocmd: `vim.api.nvim_del_augroup_by_name("lazyvim_wrap_spell")`. It removes the whole group, so soft wrap goes too.
		- **Before you switch it off:** the `<leader>az` Sidekick Spell Review key and the `nvim-spell-review` skill work from the words Neovim's spell check underlines. With spelling off by default, press `<leader>us` before you run a review.
