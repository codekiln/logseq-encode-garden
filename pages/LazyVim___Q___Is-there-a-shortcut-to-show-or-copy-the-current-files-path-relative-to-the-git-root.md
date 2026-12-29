logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/Why-doesnt-y-in-Neovim-show-a-p-entry-to-yank-the-current-files-path]], [[yazi/Q/Does yazi have a git integration that copies a file path relative to the repository root? If so, what is the keyshort?]]

- # Is there a [[nvim]] or [[LazyVim]] shortcut to quickly display, or copy, the current file's path relative to the [[git]] root?
	- Asked [[2026-12-27 Sun]].
	- ## [[AI Answer]]
		- **Short answer:** no key copies it yet, in LazyVim or in codekiln's config. The statusline displays it, shortened, and `Ctrl-g` ([[⌃]] + [[Key/G]]) displays it in full whenever Neovim's working directory is the git root. To copy it today, type `:let @+ = expand('%:.')` from a Neovim started at the git root. The smallest fix is two mappings, `<leader>fy` ([[Key/Space]] [[Key/F]] [[Key/Y]]) for the path from the git root and `<leader>fY` ([[Key/Space]] [[Key/F]] [[⇧]] + [[Key/Y]]) for the git root itself, shown as a tilde path from the home directory, such as ~/ghq/github.com/codekiln/logseq-encode-garden; see **Recommended mappings** below. Asked again on [[2026-12-28 Mon]]; the answer below gained the root-detection, picker and tilde-path parts.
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
		- **How LazyVim decides "root", which is not always the git root**
			- `LazyVim.root()` tries, in order, the language server's workspace folders, then the nearest directory holding `.git` or `lua`, then Neovim's working directory ([LazyVim `lua/lazyvim/util/root.lua` line 18](https://github.com/LazyVim/LazyVim/blob/3160cd5e6ad979e7da9130e5b96e32e25ace771b/lua/lazyvim/util/root.lua#L18)). In a monorepo a language server's folder can win over the git root. `:LazyRoot` lists what each detector found.
			- `LazyVim.root.git()` looks upward from that root for `.git` and falls back to the root itself ([same file, lines 193–199](https://github.com/LazyVim/LazyVim/blob/3160cd5e6ad979e7da9130e5b96e32e25ace771b/lua/lazyvim/util/root.lua#L193-L199)). It is what `<leader>gg` ([[Key/Space]] [[Key/G]] [[Key/G]]) "Lazygit (Root Dir)" and `<leader>gl` ([[Key/Space]] [[Key/G]] [[Key/L]]) "Git Log" use ([`keymaps.lua` lines 172 and 179](https://github.com/LazyVim/LazyVim/blob/3160cd5e6ad979e7da9130e5b96e32e25ace771b/lua/lazyvim/config/keymaps.lua#L172)). Neither copies anything.
			- `Snacks.git.get_root(path)` finds the git root of a file's own path, not of the working directory ([snacks.nvim `lua/snacks/git.lua` lines 29–45](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/git.lua#L29-L45)), so it stays right for a file in another repository or a worktree.
		- **Built-in pieces**
			- `expand('%:p')` is the absolute path, `expand('%:.')` the path relative to the working directory, `expand('%:~')` the path from the home directory as a tilde path, and `fnamemodify(root, ':~')` does the same for any path. Neovim 0.13.0 has `vim.fs.root(0, '.git')` and `vim.fs.relpath(root, path)` ([`:help vim.fs.root()`](https://neovim.io/doc/user/lua.html#vim.fs.root())), which together give the path from the git root with no plugin.
		- **Snacks pickers.** In the [[nvim/Plugin/snacks.nvim/Explorer]] the [[Key/Y]] key yanks the absolute path. A file picker's own yank action copies the item's `file` field, which is relative to the picker's directory ([snacks.nvim `lua/snacks/picker/actions.lua` lines 581–594](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/picker/actions.lua#L581-L594)); LazyVim binds no key to it.
		- **Recommended mappings** — two keys, checked free on [[2026-12-28 Mon]] in a headless Neovim 0.13.0 on the deployed config: the two keys above. Neither they nor `<leader>y` ([[Key/Space]] [[Key/Y]]) held a mapping. They sit in the file group beside `<leader>ff` ([[Key/Space]] [[Key/F]] [[Key/F]]) and `<leader>fr` ([[Key/Space]] [[Key/F]] [[Key/R]]), and a leader key lists itself in [[nvim/Plugin/which-key.nvim]], unlike the yank key followed by a letter. Each copies to the system clipboard and unnamed registers and shows the result in a notification, so it both displays and yanks. The root is copied as a tilde path, via the `:~` filename modifier; the relative path needs no tilde.
			- ```lua
			  -- <leader>fy: copy the buffer's path from its git root. <leader>fY: copy the git root, as a ~/ path.
			  local function git_root_of_buffer()
			    local path = vim.api.nvim_buf_get_name(0)
			    if path == "" or vim.bo.buftype ~= "" then
			      path = vim.uv.cwd()
			    end
			    return Snacks.git.get_root(path), path
			  end
			  local function yank(text, label)
			    vim.fn.setreg("+", text)
			    vim.fn.setreg('"', text)
			    vim.notify(label .. ": " .. text)
			  end
			  vim.keymap.set("n", "<leader>fy", function()
			    local root, path = git_root_of_buffer()
			    if not root or vim.bo.buftype ~= "" or vim.api.nvim_buf_get_name(0) == "" then
			      return vim.notify("No file in a git repository", vim.log.levels.WARN)
			    end
			    yank(vim.fs.relpath(root, path) or vim.fn.fnamemodify(path, ":."), "Yanked path from git root")
			  end, { desc = "Yank File Path from Git Root" })
			  vim.keymap.set("n", "<leader>fY", function()
			    local root = git_root_of_buffer()
			    if not root then
			      return vim.notify("Not in a git repository", vim.log.levels.WARN)
			    end
			    yank(vim.fn.fnamemodify(root, ":~"), "Yanked git root")
			  end, { desc = "Yank Git Root Path" })
			  ```
			- **Checked** on [[2026-12-28 Mon]]: `<leader>fy` on `pages/LazyVim.md` in this worktree copied `pages/LazyVim.md`; on the dotfiles checkout's `README.md` it copied `README.md`; in an unnamed buffer it warned. `<leader>fY` copied `/home/codekiln/ghq/…/.worktrees/q-nvim-git-root-path` as an absolute path, and `fnamemodify(…, ':~')` of that gave `~/ghq/github.com/codekiln/logseq-encode-garden/.worktrees/q-nvim-git-root-path`; the final mapping uses the tilde form.
			- This replaces the earlier earlier yank-root proposal's key, not its logic. Nothing in the dotfiles has changed; codekiln routes it.
		- In a Logseq garden, the page's name is often the better thing to paste, and [[lsg]] has a key for it: [[lsg/Q/Is-there-a-quick-way-in-lsg-Neovim-to-yank-the-Logseq-namespace-path-of-the-current-page]].
