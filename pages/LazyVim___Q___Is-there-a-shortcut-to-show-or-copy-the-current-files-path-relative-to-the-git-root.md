logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/Why-doesnt-y-in-Neovim-show-a-p-entry-to-yank-the-current-files-path]], [[yazi/Q/Does yazi have a git integration that copies a file path relative to the repository root? If so, what is the keyshort?]]

- # Is there a [[nvim]] or [[LazyVim]] shortcut to quickly display, or copy, the current file's path relative to the [[git]] root?
	- Asked [[2026-12-27 Sun]].
	- ## [[AI Answer]]
		- **Short answer:** the question behind the question is "where am I?", and the answer is a statusline that always shows the repository, the worktree and the file's path from its git root, with no key to press and nothing that disappears. LazyVim's statusline does not show that yet: its path is relative to Neovim's working directory and cut with … after three parts, so a worktree's copy of a page can look like the primary checkout's. One component in codekiln's `lualine.lua` fixes it; see **Where am I, always on screen** below. Ctrl-g ([[⌃]] + [[Key/G]]) is no help, because its message is a pop-up that noice takes down after about three seconds (in a test here; it looked shorter on codekiln's screen), and a message that has gone comes back with `<leader>n` ([[Key/Space]] [[Key/N]]) or `<leader>snl` ([[Key/Space]] [[Key/S]] [[Key/N]] [[Key/L]]). Copying the path is the smaller half: no key copies it yet, and the two mappings under **Recommended mappings** (`<leader>fy` ([[Key/Space]] [[Key/F]] [[Key/Y]]), `<leader>fY` ([[Key/Space]] [[Key/F]] [[⇧]] + [[Key/Y]])) now show what they copied for ten seconds, where the earlier version's notification lasted about three.
		- **Where am I, always on screen**
			- Tmux and Neovim already show part of it. The tmux status line shows the session name, and codekiln's Neovim statusline shows the git branch. A worktree's folder is named after its branch, but the statusline does not say which repository the branch belongs to or whether the file is in a worktree. [[LazyVim/Q/Is-there-a-quick-way-to-tell-whether-a-buffers-file-is-in-the-primary-checkout-or-a-git-worktree]] is the garden page for the worktree half; its answer is a worktree name component that shows nothing in the primary checkout.
			- **Recommended: one statusline component** that replaces LazyVim's shortened path with the git root as a tilde path, then the file's path from that root. It uses `Snacks.git.get_root()`, which finds the root of the file's own path, so it is right in a worktree and for a file in another repository. A worktree's root contains `.worktrees/<name>`, which makes the two look different without a separate worktree label.
			- ```lua
			  -- In the opts function of lua/plugins/lualine.lua: the repository, the worktree and the file's path from its git root.
			  local function where_am_i()
			    local name = vim.api.nvim_buf_get_name(0)
			    if name == "" or vim.bo.buftype ~= "" then
			      return ""
			    end
			    local root = Snacks.git.get_root(name)
			    if not root then
			      return vim.fn.fnamemodify(name, ":~")
			    end
			    return vim.fn.fnamemodify(root, ":~") .. "  " .. vim.fs.relpath(root, name)
			  end
			  local lualine_c = opts.sections.lualine_c
			  lualine_c[#lualine_c] = { where_am_i } -- replaces LazyVim's shortened path
			  ```
			- **Checked** on [[2026-12-28 Mon]] in a Neovim 0.13.0 running in a terminal 150 columns wide, with the component applied to the running statusline and codekiln's dotfiles unchanged. On `pages/LazyVim.md` in the primary checkout the statusline read `~/ghq/github.com/codekiln/logseq-encode-garden  pages/LazyVim.md`. In this worktree it read `…logseq-encode-garden/.worktrees/q-git-root-path-display  pages/LazyVim.md`, cut at the left by lualine because the line is wider than the window, with the worktree's name and the file in view.
			- **Other ways, and why they rank lower**
				- **The same text in a winbar** (the top line of each window) would work, but `lsg` already puts the Logseq page's name there on Logseq pages, with `<leader>uB` ([[Key/Space]] [[Key/U]] [[⇧]] + [[Key/B]]) to switch it off (the `lsg` plugin's `lua/lsg/winbar.lua` sets a winbar only when the window has none). A second one would fight it. `<leader>uP` ([[Key/Space]] [[Key/U]] [[⇧]] + [[Key/P]]) is taken too: it toggles "Format Logseq Page on Save".
				- **Lualine's path with no ellipsis.** `LazyVim.lualine.pretty_path({ length = 0 })` keeps every part of the path ([LazyVim `lua/lazyvim/util/lualine.lua` lines 82–150](https://github.com/LazyVim/LazyVim/blob/3160cd5e6ad979e7da9130e5b96e32e25ace771b/lua/lazyvim/util/lualine.lua#L82-L150)), and `relative = "root"` makes it relative to LazyVim's root rather than the working directory. It still shows no repository and no worktree.
				- **A notification** is the pop-up this page started from, so it is for copying, not for staying oriented.
		- **What the author of the LV4AD book says** — [[Person/Dusty Phillips]] wrote [[LV4AD]]. I read all 20 chapters on the book's site on [[2026-12-28 Mon]]. None covers lualine, the statusline as a way to see where you are, or a winbar. His only word on a statusline is a passing one in chapter 20, where he says that Neovim GUIs "optionally ship with their own bufferline, statusline, or file tree, but they are generally inferior to the ones that ship with LazyVim" ([chapter 20](https://lazyvim-ambitious-devs.phillips.codes/course/chapter-20/)). Three passages bear on the question.
			- **His stated view: the root and the working directory differ, and `:pwd` tells you the working directory.** In [chapter 4, "The Difference Between 'Root' and 'Cwd'"](https://lazyvim-ambitious-devs.phillips.codes/course/chapter-4/#_the_difference_between_root_and_cwd) ([[LV4AD/Ch/04 Opening Files/02 Root vs Cwd]]): "Use :pwd to see what the current directory is." He says the root directory "is not a Vim concept, but is instead a Language Server Protocol (LSP) concept" and "is the directory that the LSP infers is the 'home' directory of the currently open file", and warns that "it can sometimes be confusing, especially if you are working in a monorepo or if you have root directories in places you don't expect" ([section 4.2.2](https://lazyvim-ambitious-devs.phillips.codes/course/chapter-4/#_root_directory)).
			- **His stated view: nvim-treesitter-context shows where you are inside a file.** In [chapter 11, "Context"](https://lazyvim-ambitious-devs.phillips.codes/course/chapter-11/#_context): "The nvim-treesitter-context extra is a helpful way to know where you are in the current file", because it "pins the lines that define those types to the top of the editor." That answers "where in the file", where this page asks "which repository and which file".
			- **His stated view: jumping around makes you "a little lost", and the cure is the jump list.** In [chapter 3, "Jump History"](https://lazyvim-ambitious-devs.phillips.codes/course/chapter-3/#_jump_history): "All this jumping around can make you feel a little lost. Luckily, there are two super-useful keybindings for going back to places you previously jumped."
			- **My inference, not his words:** he treats "root versus cwd" as a thing to learn and check with `:pwd`, so he would probably accept a statusline that shows the root as a way to stop checking. He says nothing about worktrees, and his root is the language server's guess, which can differ from the git root this page's component uses, so his advice and this page's component can disagree in a monorepo.
		- **How long a message stays, and how to get it back**
			- Neovim 0.13.0 here shows `Ctrl-g`'s text through [[nvim/Plugin/noice.nvim]], which hands it to the notification view of [[nvim/Plugin/snacks.nvim]]'s notifier. The notifier's default is `timeout = 3000` ([snacks.nvim `lua/snacks/notifier.lua` line 113](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/notifier.lua#L113)); noice's own small "mini" view uses `timeout = 2000` ([noice.nvim `lua/noice/config/views.lua` line 170](https://github.com/folke/noice.nvim/blob/7bfd942445fb63089b59f97ca487d605e715f155/lua/noice/config/views.lua#L170)). Codekiln's config sets neither. In a test in a real terminal on [[2026-12-28 Mon]], the `Ctrl-g` ([[⌃]] + [[Key/G]]) pop-up was on screen 1.7 seconds after the key and gone at 3.2.
			- A call to `vim.notify` can pass `{ timeout = 10000 }`, in milliseconds, and `timeout = false` keeps the message until it is dismissed. In the same test a 10-second notification was still on screen at 8 seconds and gone at 12.
			- Bring back a gone message with these keys, all defined in [LazyVim `lua/lazyvim/plugins/ui.lua` lines 227–233 and 285–293](https://github.com/LazyVim/LazyVim/blob/3160cd5e6ad979e7da9130e5b96e32e25ace771b/lua/lazyvim/plugins/ui.lua#L227-L233):
				- `<leader>n` ([[Key/Space]] [[Key/N]]) "Notification History": a picker of past notifications, from snacks.nvim.
				- `<leader>snl` ([[Key/Space]] [[Key/S]] [[Key/N]] [[Key/L]]) "Noice Last Message": the last message, from noice. `<leader>snh` ([[Key/Space]] [[Key/S]] [[Key/N]] [[Key/H]]) shows noice's history, and the `:Noice all` command all of it.
				- `<leader>un` ([[Key/Space]] [[Key/U]] [[Key/N]]) "Dismiss All Notifications", and the `:Noice dismiss` command does the same in noice.
			- **Checked** on [[2026-12-28 Mon]]: after `Ctrl-g`, `<leader>n` listed `"pages/LazyVim.md" line 1 of 12 --8%-- col 1` and `<leader>snl` showed it too. The two cards are on [[LazyVim/Keyshort/Notification/Bring-Back-a-Message-That-Disappeared]].
		- **What displays it**
			- **The statusline.** LazyVim's [[nvim/Plugin/lualine.nvim]] setup shows the file's path relative to Neovim's working directory, or to the root LazyVim detects when the file is outside the working directory ([LazyVim `lua/lazyvim/util/lualine.lua` lines 82–150](https://github.com/LazyVim/LazyVim/blob/3160cd5e6ad979e7da9130e5b96e32e25ace771b/lua/lazyvim/util/lualine.lua#L82-L150)). A path of more than three parts keeps its first part and its last two, with `…` between.
			- **`Ctrl-g`** prints the buffer's name, which is relative to the working directory for a file under it ([Neovim `:help CTRL-G`](https://neovim.io/doc/user/editing.html#CTRL-G)), in a pop-up that goes after about three seconds. `:echo expand('%:.')` prints the same path alone.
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
			- `expand('%:p')` is the absolute path, `expand('%:.')` the path relative to the working directory, `expand('%:~')` the path from the home directory as a tilde path, and `fnamemodify(root, ':~')` does the same for any path. Neovim 0.13.0 has `vim.fs.root(0, '.git')` and `vim.fs.relpath(root, path)` ([`:help vim.fs.root()`](https://neovim.io/doc/user/lua.html#vim.fs.root())), which together return the path from the git root with no plugin.
		- **Snacks pickers.** In the [[nvim/Plugin/snacks.nvim/Explorer]] the [[Key/Y]] key yanks the absolute path. A file picker's own yank action copies the item's `file` field, which is relative to the picker's directory ([snacks.nvim `lua/snacks/picker/actions.lua` lines 581–594](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/picker/actions.lua#L581-L594)); LazyVim binds no key to it.
		- **Recommended mappings** — two keys, checked free on [[2026-12-28 Mon]] in a headless Neovim 0.13.0 on the deployed config: the two keys above. Neither they nor `<leader>y` ([[Key/Space]] [[Key/Y]]) held a mapping. They sit in the file group beside `<leader>ff` ([[Key/Space]] [[Key/F]] [[Key/F]]) and `<leader>fr` ([[Key/Space]] [[Key/F]] [[Key/R]]), and a leader key lists itself in [[nvim/Plugin/which-key.nvim]], unlike the yank key followed by a letter. Each copies to the system clipboard and unnamed registers and shows the result in a notification that stays for ten seconds, so it both displays and yanks. The root is copied as a tilde path, via the `:~` filename modifier; the relative path needs no tilde.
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
			    vim.notify(label .. ": " .. text, vim.log.levels.INFO, { timeout = 10000 })
			  end
			  vim.keymap.set("n", "<leader>fy", function()
			    local root, path = git_root_of_buffer()
			    if not root or vim.bo.buftype ~= "" or vim.api.nvim_buf_get_name(0) == "" then
			      return vim.notify("No file in a git repository", vim.log.levels.WARN, { timeout = 10000 })
			    end
			    yank(vim.fs.relpath(root, path) or vim.fn.fnamemodify(path, ":."), "Yanked path from git root")
			  end, { desc = "Yank File Path from Git Root" })
			  vim.keymap.set("n", "<leader>fY", function()
			    local root = git_root_of_buffer()
			    if not root then
			      return vim.notify("Not in a git repository", vim.log.levels.WARN, { timeout = 10000 })
			    end
			    yank(vim.fn.fnamemodify(root, ":~"), "Yanked git root")
			  end, { desc = "Yank Git Root Path" })
			  ```
			- **Checked** on [[2026-12-28 Mon]]: `<leader>fy` on `pages/LazyVim.md` in this worktree copied `pages/LazyVim.md`; on the dotfiles checkout's `README.md` it copied `README.md`; in an unnamed buffer it warned. `<leader>fY` copied `/home/codekiln/ghq/…/.worktrees/q-nvim-git-root-path` as an absolute path, and `fnamemodify(…, ':~')` of that gave `~/ghq/github.com/codekiln/logseq-encode-garden/.worktrees/q-nvim-git-root-path`; the final mapping uses the tilde form.
			- **Checked again** on [[2026-12-28 Mon]] with the ten-second timeout: both mappings called `vim.notify` with `{ timeout = 10000 }`, `<leader>fy` copied `pages/LazyVim.md`, `<leader>fY` copied the `~/ghq/…` root, and an unnamed buffer got the warning.
			- This replaces the earlier yank-root proposal's key, not its logic. Nothing in the dotfiles has changed; codekiln routes it.
		- In a Logseq garden, the page's name is often the better thing to paste, and [[lsg]] has a key for it: [[lsg/Q/Is-there-a-quick-way-in-lsg-Neovim-to-yank-the-Logseq-namespace-path-of-the-current-page]].
