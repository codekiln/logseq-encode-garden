logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[git/worktree]], [[LazyVim/Q/Is-there-a-shortcut-to-show-or-copy-the-current-files-path-relative-to-the-git-root]]

- # Is there a quick way to tell, in a given [[nvim]] buffer, whether the file is in the repository's primary checkout or in a [[git/worktree]]?
	- Asked [[2026-12-27 Sun]].
	- ## [[AI Answer]]
		- **Short answer:** no key answers it. The statusline answers it in a Neovim started in the primary checkout: a buffer from a worktree shows a `󱉭` icon with the worktree's folder name, and its path starts with `.worktrees/`. A Neovim started inside the worktree shows neither, since the worktree is its working directory. There, `:lua =vim.b.gitsigns_status_dict.gitdir` settles it: a worktree's value ends in `.git/worktrees/<name>`, the primary checkout's in `.git`.
		- **What the statusline shows**
			- LazyVim puts a root-directory component first in the statusline's middle section. It appears only when the buffer's root differs from Neovim's working directory, and shows the root folder's name ([LazyVim `lua/lazyvim/util/lualine.lua` lines 152–193](https://github.com/LazyVim/LazyVim/blob/3160cd5e6ad979e7da9130e5b96e32e25ace771b/lua/lazyvim/util/lualine.lua#L152-L193), placed in [`lua/lazyvim/plugins/ui.lua` lines 98–111](https://github.com/LazyVim/LazyVim/blob/3160cd5e6ad979e7da9130e5b96e32e25ace771b/lua/lazyvim/plugins/ui.lua#L98-L111)). A worktree is its own root, because LazyVim finds a root by the nearest `.git`, and a worktree has a `.git` file.
			- The path component is relative to the working directory, so from the primary checkout a worktree's file reads `.worktrees/…/pages/LazyVim.md`. The worktree's name is the part the `…` hides.
			- The branch component shows the branch the buffer's file is on. A worktree's branch differs from the primary checkout's, which is a hint and no more: the primary checkout can be on any branch.
		- **What settles it in any Neovim**
			- `:lua =vim.b.gitsigns_status_dict.gitdir` — [[nvim/Plugin/gitsigns.nvim]] keeps the buffer's `.git` directory there ([gitsigns.nvim `doc/gitsigns.txt` lines 1620–1630](https://github.com/lewis6991/gitsigns.nvim/blob/af9d944f1975414b5642cc189fb80af65f04d547/doc/gitsigns.txt#L1620-L1630)). Git keeps each worktree's own data under the primary checkout's `.git/worktrees/<name>` ([`git worktree`, Details](https://git-scm.com/docs/git-worktree#_details)).
			- `yp` then paste, or `1` then `Ctrl-g`, for the absolute path, where `/.worktrees/<name>/` shows. This relies on codekiln's worktrees living under `.worktrees/`, per [[My/Pref/Dev/Tool/git/Worktree]].
			- `:!git -C %:p:h rev-parse --absolute-git-dir` — the same directory, straight from git.
		- **Checked** on [[2026-12-27 Sun]] in a headless Neovim 0.13.0 running the deployed config, started in the garden's primary checkout with `pages/LazyVim.md` open from the checkout and from the worktree `.worktrees/q-lazyvim-paths-and-worktree`:
			- Primary checkout's buffer: statusline `NORMAL  main … pages/LazyVim.md`, `gitdir` ending in `logseq-encode-garden/.git`.
			- Worktree's buffer: statusline `NORMAL  q-lazyvim-paths-and-worktree  󱉭 q-lazyvim-paths-and-worktree … .worktrees/…/pages/LazyVim.md`, `gitdir` ending in `logseq-encode-garden/.git/worktrees/q-lazyvim-paths-and-worktree`.
			- Started inside the worktree, the statusline showed the branch and the file name, with no `󱉭` component.
			- No Normal-mode mapping's description mentions a worktree.
		- **The smallest change that would add it** — a statusline component in codekiln's dotfiles, `chezmoi/dot_config/nvim/lua/plugins/lualine.lua`, that names the worktree and stays empty in the primary checkout, so it reads the same wherever Neovim started. The function returned `q-lazyvim-paths-and-worktree` for the worktree's buffer and nothing for the primary checkout's in the same check; its place in the statusline is untested. Nothing in the dotfiles has changed.
			- ```lua
			  -- In the opts function of lua/plugins/lualine.lua: the buffer's git worktree, after the branch.
			  table.insert(opts.sections.lualine_b, {
			    function()
			      local gitdir = (vim.b.gitsigns_status_dict or {}).gitdir or ""
			      local name = gitdir:match("/worktrees/([^/]+)/?$")
			      return name and ("worktree " .. name) or ""
			    end,
			  })
			  ```
