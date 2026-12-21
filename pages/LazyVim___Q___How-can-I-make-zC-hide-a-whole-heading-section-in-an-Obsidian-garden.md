logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Obsidian/Plugin/Foldstate]], [[LazyVim/Q/Why-doesnt-a-collapsed-block-fold-after-the-page-reloads]]

- # How can I make `zC` hide a whole heading section in an [[Obsidian]] garden in [[LazyVim]]?
	- Asked [[2026-12-21 Mon]]. With the cursor at the end of `## About Apples`, `zC` should leave `## About Apples` followed by `## About Bananas`, but `- paragraph 4` still shows:
		- ```markdown
		  ## About Apples
		  
		  - paragraph 1
		  - paragraph 2
		  - paragraph 3
		  
		  - paragraph 4
		  
		  ## About Bananas
		  
		  - paragraph 1
		  
		  
		  ## About Cherries
		  ```
	- ## [[AI Answer]]
		- **Short answer:** the folding is right; the dotfiles' fold-key wrapper trips a Neovim bug. In an Obsidian vault, `zC` runs the real `zC` and then writes [[Obsidian/Plugin/Foldstate]]'s ` %% fold %%` marker onto the heading line. That one-line edit leaves Neovim's cached fold levels stale below the blank line, so the closed fold shrinks to end before `- paragraph 4`. Until the dotfiles are fixed, press `zC`, then `zx`, then `zc`.
		- **Where the wrapper lives:** [codekiln/dotfiles `chezmoi/dot_config/nvim/lua/config/obsidian_folds.lua` L141–149](https://github.com/codekiln/dotfiles/blob/adecc047c3dca753ef6a934e10c83dbb404a7ddd/chezmoi/dot_config/nvim/lua/config/obsidian_folds.lua#L141-L149) remaps `zC` in vaults; it came in with #578, "keep fold state in Obsidian notes". After the real `zC` it calls `M.reconcile` ([L109](https://github.com/codekiln/dotfiles/blob/adecc047c3dca753ef6a934e10c83dbb404a7ddd/chezmoi/dot_config/nvim/lua/config/obsidian_folds.lua#L109)), which appends the marker.
		- **Seen** in Neovim 0.13.0, headless, on the note above in a folder with `.obsidian/`:
			- `normal! zC` on line 1, which skips the mapping, closes lines 1–7, `- paragraph 4` included. [[nvim/treesitter]] folding gets the section right.
			- The mapped `zC` writes the marker and closes only lines 1–6.
			- After the edit, `vim.treesitter.foldexpr(7)` still returns `2`, but `foldlevel(7)` reads `0`. The same happens in `nvim --clean` with `foldexpr=v:lua.vim.treesitter.foldexpr()` and a single `nvim_buf_set_lines` on line 1, so the stale fold cache is Neovim's bug, not LazyVim's or the wrapper's. Waiting a second doesn't clear it; `zx` does.
			- Opening a note whose heading already carries ` %% fold %%` closes lines 1–7. Only the first `zC`, the one that writes the marker, comes out short.
		- **By hand, today:** `zC` `zx` `zc`. `zx` recomputes the folds and opens them; `zc` closes lines 1–7, and the marker is already there, so nothing is rewritten. A second `zC` in place of `zc` works too. Checked headless with the mapped keys on the note above.
		- **Fix in progress in the dotfiles:** after `reconcile` writes a marker, run `normal! zx` in that window, then close the marked folds again with `M.close_marked`. With that change, the first `zC` closes lines 1–7, and `zO` removes the marker and opens the section. dot-manager has the change.
