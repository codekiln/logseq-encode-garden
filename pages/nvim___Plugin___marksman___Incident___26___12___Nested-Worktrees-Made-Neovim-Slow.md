see-also:: [[Marksman]], [[My/Pref/Dev/Tool/git/Worktree]], [[nvim/Plugin/bufferline.nvim]]

- [[2026-12-09 Wed]] A [[Neovim]] 0.12.7 session running [[LazyVim]] in the main checkout of a work repository grew to 7 GB and took seconds for each action. The cause was [[Marksman]] indexing the git worktrees nested inside that checkout, and Neovim making a buffer for every file Marksman reported on.
- # What was observed
	- The session had been open since 10:56. Opening the Snacks explorer or a file took seconds. A fresh Neovim in the same folder did both in 0.02 s.
	- The slow session held 13,879 buffers. 13,426 of them were unlisted, unloaded buffers with no filetype, each named after a `.md` file under `.claude/worktrees/`. That folder held 33 nested [[Claude/Code]] worktrees with about 25,000 Markdown files; the repository's own notes folder has 780.
	- A two-second `sample` of the process showed the main thread in `draw_tabline`, where a Lua tabline called `getbufinfo` over every buffer on each redraw. A one-line `--remote-expr` query took 27 s to answer. The session was quit.
	- ## Measured afterwards
		- A headless Neovim opened one Markdown file in the same checkout, once with the old config and once with the new one, and waited until Marksman had attached and stopped publishing diagnostics.
		- | | buffers | buffers for nested worktree files | Marksman RSS | Marksman attached after |
		  |---|---|---|---|---|
		  | old config | 14,767 | 14,320 | 2.7 GB | 200 s |
		  | new config | 1 | 0 | 118 MB | 1.9 s |
		- With the old config Marksman sent 14,767 `textDocument/publishDiagnostics` notifications and the session ended with 14,767 buffers, one per notification. The old-config run was repeated with the same counts.
- # Cause
	- Marksman 2026-02-08 reads every Markdown file under its root. It skips only paths listed in `.ignore`, `.gitignore` and `.hgignore` files, read in each folder as it descends, plus `.git` and `.hg`: [Folder.fs line 250](https://github.com/artempyanykh/marksman/blob/4340227/Marksman/Folder.fs#L250) lists the ignore files and [Folder.fs line 335](https://github.com/artempyanykh/marksman/blob/4340227/Marksman/Folder.fs#L335) reads them during the walk. It never reads `.git/info/exclude`, which is the only place that repository ignores `.claude/worktrees/`.
	- Marksman's root was the checkout's `.git`, so it indexed all 33 nested worktrees and published diagnostics for their files.
	- Neovim 0.12.7 makes a buffer for every URI in a diagnostic report: `handle_diagnostics` calls `vim.fn.bufadd` ([diagnostic.lua line 244](https://github.com/neovim/neovim/blob/v0.12.7/runtime/lua/vim/lsp/diagnostic.lua#L244)), and the pulled and workspace diagnostic paths call `vim.uri_to_bufnr` ([line 309](https://github.com/neovim/neovim/blob/v0.12.7/runtime/lua/vim/lsp/diagnostic.lua#L309), [line 544](https://github.com/neovim/neovim/blob/v0.12.7/runtime/lua/vim/lsp/diagnostic.lua#L544)).
	- What the measurement supports: one buffer per published diagnostic report, and Marksman reading the nested worktrees. What is inferred: that the 7 GB session got its buffers the same way, since it was not examined before it was quit, and that the tabline's `getbufinfo` loop over those buffers made each redraw slow.
- # Fix
	- [#417 Keep Neovim language servers lazy and inside one worktree](https://github.com/codekiln/dotfiles/issues/417), merged in [#418](https://github.com/codekiln/dotfiles/pull/418), with the spec synced in [#419](https://github.com/codekiln/dotfiles/pull/419).
	- `lua/plugins/lsp.lua` passes on diagnostics only for files with a loaded buffer, for every server and for pushed, pulled and workspace diagnostics. A file's diagnostics arrive when it is opened: a file whose 4 diagnostics were dropped while closed showed all 4 once opened.
	- `lua/plugins/marksman.lua` runs `git worktree list` with `vim.system` before Marksman starts, and writes a `.ignore` holding `/*/` into each git-ignored folder that holds nested worktrees. It warns instead when a worktree sits directly in the checkout or in a folder git does not ignore.
		- A bare `*` in that `.ignore` would also keep Marksman out, but ripgrep and fd read a parent folder's `.ignore` as well, and in a test `*` hid every file from `rg --files` run inside a nested worktree. `/*/` names only the folders directly inside and hid none.
	- With the new config, a wiki link in the main checkout still resolved to its file, and a file opened inside a nested worktree got that worktree as the Marksman client's root.
	- `lsg lsp`, pyright, ruff, vtsls and lua_ls were checked in repositories with nested worktrees and published nothing for files inside them, so they were left unchanged. `lsg lsp` reads only `pages/` and `journals/`; lua_ls reads `.git/info/exclude`.
- # What stays open
	- Marksman calls a linked worktree's root "bogus", because its `.git` is a file and Marksman looks for a `.git` folder ([Folder.fs line 257](https://github.com/artempyanykh/marksman/blob/4340227/Marksman/Folder.fs#L257)). Inside a nested worktree, links between files do not resolve: a definition request returned nothing. This was the same before the fix.
	- Nested worktree folders exist in at least 15 repositories under [[ghq]]. In 6 of them git does not ignore the folder, so Marksman still indexes those worktrees, and the editor warns.
	- A new nested worktree created while Marksman runs is covered by the existing `.ignore`; whether Marksman's file watching adds its files was not tested.
