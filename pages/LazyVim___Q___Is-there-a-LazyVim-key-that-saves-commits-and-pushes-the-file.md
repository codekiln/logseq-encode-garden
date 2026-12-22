logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/How-can-LazyVim-save-buffers-automatically-so-a-buffer-rarely-holds-unsaved-changes]]

- # Is there a [[LazyVim]] key that saves the file, commits it, and pushes it, in as few keystrokes as Cmd-S?
	- "Ideally, it would be like one keystroke to put me in normal mode, and then like a 2 keystroke option to save and commit, and then maybe an additional keystroke, or maybe a different keystroke to save and commit and push. … I think of committing and pushing as saving, and I want it to be as simple as like Command S or something."
	- ## [[AI Answer]]
		- **Short answer:** LazyVim has no such key; the closest is [[Lazygit]], about six keys plus a typed message. codekiln's dotfiles add one ([codekiln/dotfiles#842](https://github.com/codekiln/dotfiles/pull/842)): `Esc` then `<leader>k` saves and commits the file, `<leader>P` saves, commits and pushes. `Alt+s` and `Alt+Shift+s` do the same in one chord, even from Insert mode, which is as close to Cmd-S as this machine allows.
		- ## The keys
			- | Key                  | Mode                   | What it does                     |
			  | -------------------- | ---------------------- | -------------------------------- |
			  | `<leader>k` ("keep") | Normal                 | Save, then commit only this file |
			  | `<leader>P` ("push") | Normal                 | Save, commit, then push          |
			  | `Alt+s`              | Normal, Insert, Visual | Same as `<leader>k`              |
			  | `Alt+Shift+s`        | Normal, Insert, Visual | Same as `<leader>P`              |
			- Code: `chezmoi/dot_config/nvim/lua/config/git_save.lua`, and lines 72–86 of `chezmoi/dot_config/nvim/lua/config/keymaps.lua`, in the dotfiles. [codekiln/dotfiles#842](https://github.com/codekiln/dotfiles/pull/842) merged on [[2026-12-20 Sun]], and the keys are live in `~/.config/nvim` on this machine.
			- Why these: `k` and `P` are free at the top of the leader menu in this config and in every LazyVim extra; `K` is Keywordprg and `<leader>p` belongs to the yanky extra. The git group would cost a third key (`<leader>gc`). Checked by dumping `nvim_get_keymap` from the full config before and after: only these four keys changed.
		- ## What the commit looks like
			- Only the current file goes in. The module runs `git add -- <file>` then `git commit -- <file>`; a commit given paths commits only those paths ([git-commit `--only`](https://git-scm.com/docs/git-commit#Documentation/git-commit.txt---only)), so anything else already staged stays staged and out of it.
			- The message is generated, per the garden's git-conventions skill:
				- A page: `docs: update LazyVim/Q/…`, by page name, with `___` turned back into `/` and `%3F` into `?`.
				- A journal: `docs: update journal 2026-12-20`.
				- A new file says `add` instead of `update`. Other Markdown is `docs:`, anything else `chore:`, by path.
				- A subject over 50 characters is cut with `…`, and the whole page name goes in the body.
		- ## How the push stays safe
			- It never forces. It pushes `HEAD` to the branch's upstream; a branch with none, such as a fresh worktree branch, goes to `origin` under the same name with `-u`.
			- When the remote is ahead, it runs `git pull --rebase --autostash` and pushes again. Uncommitted changes in other files ride across the rebase ([git-pull `--autostash`](https://git-scm.com/docs/git-pull#Documentation/git-pull.txt---autostash)).
			- When the rebase conflicts, it runs `git rebase --abort`, which also puts the autostashed changes back, and shows an error: nothing pushed, the commit kept locally, resolve it in lazygit (`<leader>gg`).
			- It refuses a detached HEAD, says when the file is outside git or has nothing to commit, and never waits on a password prompt (`GIT_TERMINAL_PROMPT=0`).
			- Every git command runs in the file's own folder, so it works in any repository and in linked worktrees whatever Neovim's working directory is. It runs in the background, so hooks and the network don't freeze the editor.
			- Tested in headless Neovim 0.13.0 against scratch repositories with a bare remote, in `test/nvim-git-save.sh`: the staged-file, push, remote-ahead, conflict, worktree, long-name, outside-git and detached-HEAD cases.
		- ## In the garden's main checkout
			- Your own edits go straight to `main`, so `<leader>P` there pushes to `origin/main`. Prefer it to `<leader>k` in the garden: an unpushed commit on `main` stops an agent's fast-forward of the checkout after its pull request merges.
		- ## What LazyVim already has
			- | Key           | From                                 | What it does                                                                                                                       | Commits?                             |
			  | ------------- | ------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ |
			  | `<C-s>`       | LazyVim                              | `:w` in Normal, Insert and Visual mode                                                                                             | No                                   |
			  | `<leader>gg`  | LazyVim, [[nvim/Plugin/snacks.nvim]] | Opens [[Lazygit]] at the git root. There: `Space` stages the file, `c` opens the message, type it, `Enter`, `P` pushes, `q` closes | Yes, about six keys plus the message |
			  | `<leader>ghS` | [[nvim/Plugin/gitsigns.nvim]]        | Stage Buffer                                                                                                                       | No                                   |
			- vim-fugitive isn't installed, so `:Git commit` isn't available, and LazyVim ships no extra for it.
			- Sources: LazyVim at `855de226` maps `<C-s>` to `<cmd>w<cr><esc>` and `<leader>gg` to `Snacks.lazygit` in `lua/lazyvim/config/keymaps.lua` (lines 81 and 169), and `<leader>ghS` to `gs.stage_buffer` in `lua/lazyvim/plugins/editor.lua` (line 178). lazygit 0.68.0's `lazygit --config` lists `select: <space>`, `commitChanges: c` and `pushFiles: P`.
		- ## A Cmd-S-like single chord
			- **Super+S** is the real Cmd-S position on this keyboard, but Omarchy binds it to the scratchpad (`SUPER + S`, "Toggle scratchpad", in `/usr/share/omarchy/default/hypr/bindings/tiling.lua` line 32). Hyprland takes it before [[Ghostty]] sees it. Freeing it means rebinding the scratchpad and adding a Ghostty `keybind` that sends Neovim a key; not worth losing the scratchpad for.
			- **Ctrl+S** is LazyVim's plain save. Making it commit would shadow that default and commit on every save, including mid-thought.
			- **Alt+s** needs no terminal config: Ghostty sends it as `Esc s` and Neovim reads that as `<M-s>`. Checked by sending `M-s` and `M-S` through [[tmux]] 3.8a to Neovim, which received both in Normal and Insert mode. Neither tmux nor Hyprland binds Alt+s here. That's why the dotfiles map it: one chord from Insert mode, no Escape needed.
