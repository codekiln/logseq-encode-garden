logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/How-can-Neovim-reload-a-file-the-moment-an-AI-agent-changes-it-on-disk-without-checktime]], [[LazyVim/Q/How-can-I-merge-changes-an-AI-agent-saved-to-a-file-with-my-unsaved-edits-in-Neovim]], [[LazyVim/Q/How-can-Neovim-show-outside-changes-to-a-file-as-they-happen-like-Logseq-VS-Code-JetBrains-and-Obsidian]]

- # How can [[LazyVim]] save buffers automatically, so a buffer rarely holds unsaved changes?
	- When [[Claude Code]] or [[Codex]] changes a file that has unsaved changes in [[nvim]], Neovim can't reload it without losing them. If Neovim saved after every pause in typing, there would rarely be unsaved changes in the way.
- ## [[AI Answer]]
	- **Short answer:** Neither Neovim nor LazyVim saves on its own: Neovim has no autosave option and LazyVim has no autosave extra. [okuuva/auto-save.nvim](https://github.com/okuuva/auto-save.nvim) saves a buffer one second after leaving Insert mode or changing text in Normal mode, and at once on leaving the buffer or when Neovim loses focus. `'autowrite'` and `'autowriteall'` save only before commands that leave the buffer, which doesn't help here. In this garden [[Logseq]] sees every autosave, and format on save is already off for Markdown in this config, so autosaves don't reformat pages.
	- Checked against the auto-save.nvim README and source, the Neovim 0.12.6 help, and LazyVim at `0fa4a847` on 2026-12-05. The plugin itself was not installed or tried.
	- ## auto-save.nvim
		- A maintained fork of Pocco81's plugin of the same name: 335 stars, last push 2026-11-23, not archived.
		- Default triggers, from the README:
			- `immediate_save`: `BufLeave`, `FocusLost`, `QuitPre` and `VimSuspend` save at once.
			- `defer_save`: `InsertLeave` and `TextChanged` save after `debounce_delay`, 1000 ms by default.
			- `cancel_deferred_save`: `InsertEnter` cancels a pending save, so nothing is saved partway through typing in Insert mode. The save comes a second after `Esc`.
		- `condition` is a function of the buffer number that returns `false` for buffers not to save. It is called once when a save is triggered and again before writing, and the buffer may not be the current one. Buffers that are `nomodifiable` are never saved.
		- A spec at `~/.config/nvim/lua/plugins/auto-save.lua`, based on the README's lazy.nvim snippet:
			- ~~~lua
			  return {
			    {
			      "okuuva/auto-save.nvim",
			      version = "^1.0.0",
			      cmd = "ASToggle",
			      event = { "InsertLeave", "TextChanged" },
			      opts = {
			        condition = function(buf)
			          -- Only real files, and not commit messages.
			          return vim.bo[buf].buftype == "" and vim.bo[buf].filetype ~= "gitcommit"
			        end,
			      },
			    },
			  }
			  ~~~
		- `:ASToggle` turns it off and on. The README also shows a snacks.nvim toggle, mapped there to `<leader>uv`, which LazyVim leaves free.
		- It saves with `silent! write` (`lua/auto-save/init.lua`). `silent!` does not answer the write check: tested in Neovim 0.12.6, `silent! write` on a file changed on disk still stops at "WARNING: The file has been changed since reading it!!!". An autosave never writes over an agent's change without asking.
		- Keep `noautocmd` at its default, `false`, so `BufWritePre` and `BufWritePost` autocommands run on each autosave. The merge recipe records its base text on `BufWritePost`. With `noautocmd = true` that base goes stale after the first autosave, and the next merge compares against old text.
	- ## `'autowrite'` and `'autowriteall'`
		- `'autowrite'` writes a modified buffer before `:next`, `:make`, `:!`, `CTRL-]`, `CTRL-^`, a `:buffer` that goes to another file, and similar commands (`:help 'autowrite'`). `'autowriteall'` adds `:edit`, `:enew`, `:quit`, `:qall`, `:exit`, `:xit`, `:recover` and closing the window (`:help 'autowriteall'`). Both are off by default.
		- Neither saves after a pause in typing, on switching tmux windows, or while a buffer stays open as the agent works, which is when the agent's save lands.
	- ## Consequences in this garden
		- The Logseq desktop app watches the graph's files too. Each autosave of a half-finished block reaches Logseq within a second or two, and Logseq re-reads the page. Editing the same page in Logseq and Neovim at once gets riskier, since Logseq's copy now changes every time typing stops.
		- Half-typed text is on disk, so an agent that runs `git add` and commits in the same repo can commit it.
		- **Format on save:** LazyVim sets `vim.g.autoformat = true`, and its Markdown extra gives conform.nvim `prettier`, `markdownlint-cli2` (only when the buffer has markdownlint diagnostics) and `markdown-toc` (only when the file has a `<!-- toc -->` marker). With autosave these would run a second after every pause, and `markdownlint-cli2 --fix` puts spaces in front of Logseq's tabs. This config already sets `vim.b.autoformat = false` for Markdown in `~/.config/nvim/lua/config/autocmds.lua`, so autosaves write pages as typed. Other filetypes, such as Lua and Python, still format on every autosave, which can move text a second after leaving Insert mode. `<leader>uF` turns format on save off for the buffer, and `<leader>uf` everywhere.
	- ## Together with a file watcher
		- A watcher, from [[LazyVim/Q/How-can-Neovim-reload-a-file-the-moment-an-AI-agent-changes-it-on-disk-without-checktime]], reloads every buffer without unsaved changes as soon as an agent saves. Autosave keeps buffers in that state except while in Insert mode and for a second after it.
		- A conflict now needs the agent to save the same file during that time. Neovim then shows W12, or the write check when the autosave runs, and the three-way merge in [[LazyVim/Q/How-can-I-merge-changes-an-AI-agent-saved-to-a-file-with-my-unsaved-edits-in-Neovim]] handles it.
