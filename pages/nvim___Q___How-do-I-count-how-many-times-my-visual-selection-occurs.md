logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Obsidian/nvim/Cheat-Sheet]]

- # How do I count how many times my visual selection occurs in [[nvim]]?
	- ## [[AI Answer]]
		- **Short answer:** select the text and press `*`. The command line shows `[2/3]`: the cursor is on match 2 of 3 in the buffer. `:%s///gn` then prints `3 matches on 2 lines`. For the whole vault, run `:vimgrep //gj **/*.md` and `:echo len(getqflist())`.
		- ### In the current buffer
			- `*` in visual mode is a Neovim default mapping, `:help v_star-default`. It searches forward for the selection as literal text, so `/`, `.` and `*` match only themselves. Selecting `a/b.c*` sets the search to `\Va/b.c*`. `#` searches backward.
			- The `[x/y]` count appears because LazyVim leaves `S` out of `'shortmess'`. [[nvim/Plugin/noice.nvim]] draws it as virtual text at the end of the matched line, from its `messages.view_search = "virtualtext"` default.
			- The `[x/y]` count stops at the `'maxsearchcount'` option, 999 by default, and shows `[x/>999]` past that. For the full number:
				- `:%s///gn` reuses the last search pattern, and the `n` flag counts matches without replacing anything.
				- `:echo searchcount({'maxcount': 0}).total` prints the total alone.
		- ### Across the vault or project
			- Start nvim in the vault folder, select the text and press `*`, then:
				- `:vimgrep //gj **/*.md` puts one quickfix entry per match, `g` keeping every match on a line and `j` staying in the current buffer.
				- `:echo len(getqflist())` prints the count, and `:copen` lists the matches.
			- `<leader>sw` in visual mode opens the [[nvim/Plugin/snacks.nvim/Picker]] grep for the selection across the project root, as a fixed string. `<leader>sW` searches the current directory instead.
				- The counter at the right of the picker input, such as `3/3`, counts lines. A line holding the selection twice is listed once.
				- LazyVim passes `--word-regexp`, so a selection that starts or ends inside a word, such as `b.c` inside `ab.c`, isn't found.
			- From a shell, `rg -F -o 'a/b.c*' -g '*.md' | wc -l` counts every match.
		- ### How this was checked
			- Each keystroke ran in a headless Neovim 0.12.7 with the LazyVim config from [[My/Repo/GitHub/codekiln/dotfiles]], on test files holding `a/b.c*` three times in one file and once in another. `*` gave `[2/3]`, `:%s///gn` gave `3 matches on 2 lines`, `:vimgrep` gave 4 entries and the `<leader>sw` picker listed 3 lines.
			- The [[nvim/Plugin/noice.nvim]] virtual text came from reading the plugin source; a headless run draws no screen.
