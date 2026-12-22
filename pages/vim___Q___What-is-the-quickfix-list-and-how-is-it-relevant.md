logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LV4AD/Ch/10-Programming-Language-Support]], [[nvim/Plugin/snacks.nvim/Picker/Q/How-can-I-grep-only-a-contiguous-range-of-files-such-as-one-Logseq-namespace]], [[LazyVim/Q/Does LazyVim integrate with rg?]]

- # In [[vim]], `:cclose` is for the quickfix menu. What is the quickfix menu and how is it relevant?
	- ## [[AI Answer]]
		- **Short answer:** the quickfix list is one list of file-and-line positions, such as every match of a grep or every reference to a symbol. You step through it with `]q` and `[q`, or run one edit at every entry with `:cdo`. The "menu" is the quickfix *window*, which shows the list: `:copen` opens it, `:cclose` closes it, and LazyVim toggles it with `<leader>xq`. Closing the window keeps the list, so `]q` still works.
		- **What the quickfix list is**
			- [[Answer/Official]] from Neovim's `:help quickfix` (Neovim 0.13.0 runtime docs): "In Vim the quickfix commands are used more generally to find a list of positions in files." It began as a way to jump through a compiler's errors one at a time; any command that produces positions can fill it now.
			- What fills it:
				- `:make` and `:grep`, parsed with `'errorformat'`; LazyVim sets `grepprg` to `rg --vimgrep`, so `:grep` runs [[rg]].
				- `:vimgrep /pattern/ **/*.md`, Vim's own grep.
				- LSP: `:help vim.lsp.buf.references()` "Lists all the references to the symbol under the cursor in the quickfix window." Neovim maps it to `grr`; LazyVim maps `gr` to a picker instead.
				- Diagnostics: `vim.diagnostic.setqflist()`.
				- Any plugin, through `setqflist()`.
			- Neovim keeps the last ten lists (`'chistory'`), so a new grep doesn't lose the old one: `:colder` and `:cnewer` move between them.
			- The window holds a buffer with `'buftype'` `quickfix`. `<CR>` on a line jumps to that position. Only one quickfix window can be open (`:help :copen`).
		- **The location list is the same thing, per window**
			- [[Answer/Official]] from `:help location-list`: "A location list is a quickfix list tied to one window." Each window can have its own, and every quickfix command has a location-list twin with `l` in place of `c`.
				- | Quickfix list                 | Location list                   |
				  | ----------------------------- | ------------------------------- |
				  | One for the whole Neovim      | One per window                  |
				  | `:grep`, `:vimgrep`, `:make`  | `:lgrep`, `:lvimgrep`, `:lmake` |
				  | `:copen` / `:cclose`          | `:lopen` / `:lclose`            |
				  | `:cnext` `]q` / `:cprev` `[q` | `:lnext` `]l` / `:lprev` `[l`   |
				  | `:cdo`, `:cfdo`               | `:ldo`, `:lfdo`                 |
			- `gO` in a help page or a Markdown file puts the headings in a location list, so it closes with `:lclose`, not `:cclose`.
		- **The core commands**
				- | Command               | What it does                                                           |
				  | --------------------- | ---------------------------------------------------------------------- |
				  | `:copen` / `:cclose`  | Open or close the quickfix window                                      |
				  | `:cwindow`            | Open the window only when the list has valid entries                   |
				  | `]q` / `[q`           | Next or previous entry (`:cnext` / `:cprev`), window open or not       |
				  | `:cfirst` / `:clast`  | First or last entry                                                    |
				  | `:cdo {cmd}`          | Run `{cmd}` at every entry, such as `:cdo s/foo/bar/ \| update`        |
				  | `:cfdo {cmd}`         | Run `{cmd}` once in each file, such as `:cfdo %s/foo/bar/ge \| update` |
				  | `:colder` / `:cnewer` | Go back to the previous list, or forward again                         |
				  | `:Cfilter /pat/`      | New list of only the entries matching `pat` (`:packadd cfilter`)       |
			- `:cdo` touches only the lines in the list; `:cfdo` touches whole files. Without `!` they stop at a buffer with unsaved changes, so end `{cmd}` with `| update`.
		- **Why it matters in my LazyVim**
			- The quickfix list turns any search into a list I can step through and edit across files, without keeping the picker open.
			- **LazyVim keys** (LazyVim at `855de226`, 2026-12-08):
					- | Key          | What it does                                        |
					  | ------------ | --------------------------------------------------- |
					  | `<leader>xq` | Toggle the quickfix window (`:copen` / `:cclose`)   |
					  | `<leader>xl` | Toggle the location list window                     |
					  | `<leader>xQ` | The quickfix list in [[nvim/Plugin/trouble.nvim]]   |
					  | `<leader>xL` | The location list in Trouble                        |
					  | `<leader>sq` | Quickfix List picker: fuzzy-search the current list |
					  | `<leader>sl` | Location List picker                                |
					  | `]q` / `[q`  | Next or previous entry; in Trouble when it is open  |
				- trouble.nvim is installed: `<leader>xx` shows diagnostics there, and `<leader>xQ` shows the quickfix list grouped by file.
			- **Send a picker's results to the quickfix list.** In any [[nvim/Plugin/snacks.nvim/Picker]], `<c-q>` sends the selected items, or every item when none is selected, to the quickfix list and opens the window. `<a-t>` sends them to Trouble instead.
				- So a grep like `<leader>/` with `phrase -- -g journals/2026_12_*` becomes a list: `<c-q>`, then `]q` through each match with the picker gone, or `:cdo s/old/new/ | update` to change every match at once.
				- `gr` on a symbol opens a references picker; `<c-q>` there gives the same list `grr` gives in plain Neovim.
				- `<leader>sd` (Diagnostics picker), then `<c-q>`, lists every diagnostic.
			- **[[lsg]] fills it too.**
				- `:Lsg unlinked`, or `<localleader>u`, puts the current page's unlinked references in the quickfix list, titled "Unlinked references", and opens the window.
				- lsg's diagnostics, such as a link to a missing asset, appear in `<leader>xx` and in the Diagnostics picker; `<c-q>` from the picker makes them a quickfix list.
				- lsg's references, through `gr`, arrive in a picker; `<c-q>` makes them a quickfix list.
		- **In the book**
			- [[LV4AD/Ch/10-Programming-Language-Support]], sections [10.4.1 Trouble and Quick Fix](https://lazyvim-ambitious-devs.phillips.codes/course/chapter-10/#_trouble_and_quick_fix) and [10.4.2 Trouble and Quick Fix from pickers](https://lazyvim-ambitious-devs.phillips.codes/course/chapter-10/#_trouble_and_quick_fix_from_pickers), introduce the quickfix window, Trouble, `]q` / `[q`, and `<c-q>` and `<a-t>` in pickers. Cards: [[LV4AD/Ch/10-Programming-Language-Support/01-Trouble-and-Quick-Fix]], [[LV4AD/Ch/10-Programming-Language-Support/02-Trouble-and-Quick-Fix-from-Pickers]].
		- **Sources and test**
			- `:help quickfix`, `:help :cclose`, `:help location-list`, `:help :cdo` in `quickfix.txt`, and `:help vim.lsp.buf.references()` in `lsp.txt`, from Neovim 0.13.0's runtime docs.
			- [LazyVim `lua/lazyvim/config/keymaps.lua`](https://github.com/LazyVim/LazyVim/blob/855de226/lua/lazyvim/config/keymaps.lua) defines `<leader>xq`, `<leader>xl`, `]q` and `[q`; [`plugins/editor.lua`](https://github.com/LazyVim/LazyVim/blob/855de226/lua/lazyvim/plugins/editor.lua) the Trouble keys; [`extras/editor/snacks_picker.lua`](https://github.com/LazyVim/LazyVim/blob/855de226/lua/lazyvim/plugins/extras/editor/snacks_picker.lua) `<leader>sq`, `<leader>sl`, `gr` and `<a-t>`.
			- [snacks.nvim `lua/snacks/picker/actions.lua`](https://github.com/folke/snacks.nvim/blob/c3c86b1f/lua/snacks/picker/actions.lua) at `c3c86b1f`: the `qflist` action that `<c-q>` runs.
			- [logseq-gardener `lua/lsg/commands.lua`](https://github.com/codekiln/logseq-gardener/blob/da42d6c9/lua/lsg/commands.lua) at `da42d6c9`: `M.unlinked` calls `setqflist` and `copen`.
			- Test: headless Neovim 0.13.0 with LazyVim in this garden, 2026-12-21.
				- A snacks grep for `quickfix` with `-g LazyVim___Q___*` found 3 matches; the `qflist` action put 3 entries in the quickfix list and opened the window, and `:cclose` closed it.
				- `:lvimgrep` filled the window's location list and left the quickfix list as it was.
				- `:Lsg unlinked` on [[rg]] filled the quickfix list with 154 entries.
