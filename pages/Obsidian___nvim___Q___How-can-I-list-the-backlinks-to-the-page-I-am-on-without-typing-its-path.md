logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/Which Obsidian plugin should I add to Neovim?]], [[Obsidian/nvim/Cheat-Sheet]]

- # How can I list the backlinks to the [[Obsidian]] page I am on in [[nvim]] without typing its path?
	- Asked 2026-12-10, about a work Obsidian vault I browse in [[LazyVim]] with [[Marksman]]. Its cheat sheet, a copy of [[Obsidian/nvim/Cheat-Sheet]], gives this line for backlinks: "From a shell, read-only: `obsidian backlinks path="Resources/Obsidian/Obsidian.md"`". In my words:
		- "This is a pretty inefficient way to find the backlinks to a page that you're on. It seems like people in the Obsidian community might have better ways to do this. The last time I asked, I think it was in my encode garden, my agents recommended that I keep using marksman rather than switching to one of the other NeoVim plugins for Obsidian. So what's the recommendation? If I need a really quick way to find the backlinks to a page, without typing the full link to the page. Is there a quick way that I can copy the Obsidian namespace name for the page? If I could do that, then if I had a keyboard shortcut to open up a terminal, and then I could do that Obsidian backlinks thing, well, that might work okay."
	- The earlier recommendation to keep Marksman is [[LazyVim/Q/Which Obsidian plugin should I add to Neovim?]].
	- The cheat sheet also says "`gr` on a page's `# Title` heading lists the pages that link to it". That vault's spec forbids a body H1, because [[QuartzMD]] renders the title from the file name or the `title:` frontmatter, and a body H1 would publish a second one. In my words:
		- "This is also rather unfortunate because I have an open spec that says that we shouldn't add an H1 to any page ... So what's the workaround?"
	- ## [[AI Answer]]
		- Written by Claude Opus 5.5 (`claude-opus-5-5`) in [[Claude Code]], 2026-12-10.
		- **Short answer:** in the page, type `:!obsidian backlinks path="%:."` and Enter. Neovim replaces `%:.` with the current file's path relative to the folder nvim started in, which is the vault path when nvim starts in the vault folder, as the cheat sheet already asks. Nothing to copy, no terminal, no config, and it works on a page with no H1.
		- ## Why `gr` can't do it on a page without an H1
			- Marksman answers `gr` only when the cursor is on a heading or a link. Its references handler looks up the element under the cursor and returns nothing when there is none ([Server.fs, `TextDocumentReferences`](https://github.com/artempyanykh/marksman/blob/4340227338f8d2b369bf38d19f029f1effb532f6/Marksman/Server.fs#L855-L880)). It takes a page's title only from an H1 ([Doc.fs, `title`](https://github.com/artempyanykh/marksman/blob/4340227338f8d2b369bf38d19f029f1effb532f6/Marksman/Doc.fs#L140)), never from the file name or a `title:` field, and it ignores YAML frontmatter. So on a page without an H1 no place in the buffer means "this page".
			- `gr` still works on any link to the page. When some other page shows a link to the page you care about, put the cursor on that link and press `gr`; the picker lists every page that links to the same target.
		- ## What I checked
			- On 2026-12-10, in the work vault, from a Neovim started in the vault folder, on its Obsidian folder note: `expand("%:.")` gave the vault path `Resources/Obsidian/Obsidian.md`, and `obsidian backlinks` with that path listed eight pages, one path per line.
			- The Obsidian CLI talks to the running app; if the app is closed, the first command opens it ([Obsidian CLI](https://help.obsidian.md/cli)). It lists backlinks to the active file in the app when `path=` is left out, which is not the file open in nvim, so keep `path="%:."`.
		- ## Copying the page's vault path, if you still want it
			- `:let @+ = expand('%:.')` copies `Resources/Obsidian/Obsidian.md` to the system clipboard.
			- `:let @+ = expand('%:.:r')` copies it without `.md`, the form a `[[Resources/Obsidian/Obsidian]]` link uses.
			- On the `:` line, `Ctrl+r %` types the current file's name in place, so `:!obsidian backlinks path="` then `Ctrl+r %` then `"` works too.
			- The dotfiles' `yp` mapping copies the absolute path, so it doesn't fit `path=`.
		- ## If you want Enter to open a backlink
			- The `:!` output is read-only. If you run it often enough that jumping matters, a user command can put the list in the quickfix list, as `:LsgUnlinked` already does for a Logseq garden's unlinked references. This is the one change I'd suggest, in `chezmoi/dot_config/nvim/lua/config/keymaps.lua` of the dotfiles, and only once the `:!` line has proved too slow:
				- ~~~lua
				  -- `:Backlinks`: list the pages that link to this one, from the Obsidian CLI, in the quickfix list.
				  vim.api.nvim_create_user_command("Backlinks", function()
				    local files = vim.fn.systemlist({ "obsidian", "backlinks", "path=" .. vim.fn.expand("%:.") })
				    vim.fn.setqflist({}, " ", {
				      title = "Backlinks",
				      items = vim.tbl_map(function(f) return { filename = f, lnum = 1 } end, files),
				    })
				    vim.cmd("copen")
				  end, { desc = "List backlinks from the Obsidian CLI" })
				  ~~~
			- I ran the body of this command headless in the work vault: it filled the quickfix list with the same eight pages, each a valid entry. I did not add it to the dotfiles.
		- ## Why this fits
			- It adds nothing. `%:.` is Neovim's own filename expansion, and the Obsidian CLI is already in the cheat sheet, which is what [[My/Principle/Simplify/Prefer Standards and Defaults]] asks for. Marksman stays the one Markdown language server, as [[LazyVim/Q/Which Obsidian plugin should I add to Neovim?]] recommended.
			- The quickfix command is a customization to make only if the plain line falls short, so it waits on a "must", not a "nice to have".
			- It keeps the no-H1 spec: no page needs an H1 or a link to itself to give Marksman a target.
