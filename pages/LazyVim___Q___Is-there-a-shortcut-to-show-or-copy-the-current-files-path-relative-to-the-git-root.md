logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/Why-doesnt-y-in-Neovim-show-a-p-entry-to-yank-the-current-files-path]], [[yazi/Q/Does yazi have a git integration that copies a file path relative to the repository root? If so, what is the keyshort?]]

- # Is there a [[nvim]] or [[LazyVim]] shortcut to quickly display, or copy, the current file's path relative to the [[git]] root?
	- Asked [[2026-12-27 Sun]].
	- ## [[AI Answer]]
		- **Short answer:** no key copies it, in LazyVim or in codekiln's config. The statusline displays it, shortened, and `Ctrl-g` displays it in full whenever Neovim's working directory is the git root. To copy it today, type `:let @+ = expand('%:.')` from a Neovim started at the git root.
		- **What displays it**
			- **The statusline.** LazyVim's [[nvim/Plugin/lualine.nvim]] setup shows the file's path relative to Neovim's working directory, or to the root LazyVim detects when the file is outside the working directory ([LazyVim `lua/lazyvim/util/lualine.lua` lines 82–150](https://github.com/LazyVim/LazyVim/blob/3160cd5e6ad979e7da9130e5b96e32e25ace771b/lua/lazyvim/util/lualine.lua#L82-L150)). A path of more than three parts keeps its first part and its last two, with `…` between.
			- **`Ctrl-g`** prints the buffer's name, which is relative to the working directory for a file under it ([Neovim `:help CTRL-G`](https://neovim.io/doc/user/editing.html#CTRL-G)). `:echo expand('%:.')` prints the same path alone.
			- Both are relative to the git root only when Neovim's working directory is the git root. `:pwd` shows the working directory.
		- **What copies a path, and which path**
			- `yp`: the absolute path. See [[LazyVim/Q/Why-doesnt-y-in-Neovim-show-a-p-entry-to-yank-the-current-files-path]].
			- `<leader>gY` "Git Browse (copy)": the file's GitHub URL, which ends in the path from the git root ([LazyVim `lua/lazyvim/config/keymaps.lua` lines 181–183](https://github.com/LazyVim/LazyVim/blob/3160cd5e6ad979e7da9130e5b96e32e25ace771b/lua/lazyvim/config/keymaps.lua#L181-L183)).
			- `:let @+ = expand('%:.')`: the path relative to the working directory.
			- From any working directory: `:let @+ = trim(system(['git', '-C', expand('%:p:h'), 'ls-files', '--full-name', expand('%:p')]))`, for a file git tracks.
		- **Checked** on [[2026-12-27 Sun]] in a headless Neovim 0.13.0 running the deployed config:
			- No Normal-mode mapping's description mentions a path except `yp` "Yank current buffer path". The mappings that say "Root Dir" open a picker, a terminal or Lazygit there. `<leader>y`, `<leader>fy` and `yP` are unmapped.
			- Started in the garden's primary checkout on `pages/LazyVim.md`: `Ctrl-g` and `expand('%:.')` gave `pages/LazyVim.md`, and the statusline showed `pages/LazyVim.md`.
			- The same Neovim on the copy of that page in a worktree: `expand('%:.')` gave `.worktrees/q-lazyvim-paths-and-worktree/pages/LazyVim.md`, which is relative to the working directory, while the path from that worktree's git root is `pages/LazyVim.md`.
		- **The smallest change that would add it** — one keymap in codekiln's dotfiles, `chezmoi/dot_config/nvim/lua/config/keymaps.lua`. [[LazyVim/Q/Why-doesnt-y-in-Neovim-show-a-p-entry-to-yank-the-current-files-path]] carries a tested proposal: `<leader>yr` copies the path from the file's own git root, using `Snacks.git.get_root()` and `vim.fs.relpath()`, beside `<leader>yp` for the absolute path. In the check it copied `pages/LazyVim.md` for both the primary checkout's page and the worktree's. Nothing in the dotfiles has changed.
		- In a Logseq garden, the page's name is often the better thing to paste, and [[lsg]] has a key for it: [[lsg/Q/Is-there-a-quick-way-in-lsg-Neovim-to-yank-the-Logseq-namespace-path-of-the-current-page]].
