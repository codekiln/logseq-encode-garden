logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-22 10:22 EST
asked-by:: `nvim-orient-repo-and-path`, for `gardens-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-fable-5-2", search="Show-and-Copy-the-Repository-and-File-Path")`
date:: [[2026-12-22 Tue]]
see-also:: [[nvim]], [[LazyVim]], [[nvim/Plugin/which-key.nvim]], [[nvim/Plugin/lualine.nvim]], [[My/Dotfiles]], [[My/Principle/Own-the-System-Around-the-Models]]

- # Which keys should show and copy a Neovim buffer's repository and file path?
- ## Situation
	- Agents open files for you in [[nvim]] many times a day, and the screen often doesn't say which repository a buffer is in or where the file sits inside it. You asked for one keystroke from any buffer that shows the repository as a path from home and the file's path inside the repository, with a key or two more to copy either one or the full `~` path.
	- [[LazyVim]]'s statusline, drawn by [[nvim/Plugin/lualine.nvim]], is the only place that shows either today, and it leaves both out in the common cases:
		- It shows the repository's folder name only when LazyVim's root differs from Neovim's working folder: [`root_dir` in lualine.lua, line 154](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/util/lualine.lua#L154) defaults to `cwd = false`. `mise run tmux:ai-lazyvim` starts Neovim inside the worktree, so the root and the working folder are the same and no repository is shown.
		- It never shows the folders above the repository, so `dotfiles` and a fork of `dotfiles` look the same.
		- It cuts the file's path to three parts: [`pretty_path`, line 90](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/util/lualine.lua#L90) has `length = 3`. From the main checkout, a page in this worktree reads `.worktrees/…/pages/nvim.md`, with the worktree's name cut out.
	- Neovim's own keys answer part of it. Checked in Neovim 0.13.0 on `keymaps.lua` in your dotfiles:
		- `<C-g>` prints the path from Neovim's working folder: `"chezmoi/dot_config/nvim/lua/config/keymaps.lua" 86 lines --1%--`. That is the path in the repository only when Neovim was started at the repository's top folder. After `:cd ~/.cache` the same key prints the full path.
		- `1<C-g>` prints the full path from home: `"~/ghq/github.com/codekiln/dotfiles/chezmoi/dot_config/nvim/lua/config/keymaps.lua" 86 lines --1%--`. It doesn't say where the repository ends and the file's path begins, and it copies nothing.
		- `:let @+ = expand("%:~")` copies the full path from home. No built-in expression gives the path from the repository's top folder; `%:.` is from the working folder.
	- What LazyVim and your config add:
		- `:LazyRoot` lists the roots LazyVim found for the buffer. Its order is LSP folder, then the nearest `.git` or `lua` folder, then the working folder ([root.lua, line 18](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/util/root.lua#L18)), so in a Lua project the root can be a `lua` folder's parent, not the repository.
		- `<leader>gY` copies the file's GitHub URL, which holds the repository, the branch and the path, but only for a file that is pushed.
		- `yp`, in [your keymaps.lua, lines 3 to 13](https://github.com/codekiln/dotfiles/blob/1e2e03d608651eec7c1fcf0405e52f2cfca06d5a/chezmoi/dot_config/nvim/lua/config/keymaps.lua#L3-L13), copies the full path starting at `/Users/…`, not at `~`.
- ## Complication
	- Three different folders can each pass for "where this file is": Neovim's working folder, LazyVim's root and git's top folder. In a [[git/worktree]] under `.worktrees/`, git's top folder is the worktree, while the repository you'd name is the folder above it. Each existing key reads one of the three and none says which.
	- Any fix adds keys you would learn by hand, in your own editor, and may take a row of your screen. Which keys and how much screen is your call; an agent can't weigh what your fingers already know.
- ## Question
	- Add a `<leader>y` key group that shows and copies the repository and the paths, add an always-visible line as well, or change nothing and learn the built-in keys?
- ## Recommendation
	- Add the `<leader>y` group. `<leader>y` opens the [[nvim/Plugin/which-key.nvim]] popup with the repository, the file's path in it and the full path written beside the keys that copy them, so the view and the copy menu are the same popup: two keys to see, one more to copy. It is the way LazyVim already lays out its own keys, such as `<leader>b` listing the open buffers, and nothing in LazyVim or your config uses `<leader>y`. It takes no screen space, and it asks git, so the answer is the same wherever Neovim was started.
- ## Options
	- ### Add the `<leader>y` group
		- The popup's rows after `<leader>y` in `keymaps.lua` of your dotfiles, as text:
			- ~~~
			  r  Copy repository: ~/ghq/github.com/codekiln/dotfiles
			  n  Copy repository name: github.com/codekiln/dotfiles
			  f  Copy path in repository: chezmoi/dot_config/nvim/lua/config/keymaps.lua
			  p  Copy full path: ~/ghq/github.com/codekiln/dotfiles/chezmoi/dot_config/nvim/lua/config/keymaps.lua
			  y  Show Repository and Path
			  ~~~
		- In a page of this worktree, the `r` row reads `Copy repository: ~/ghq/github.com/codekiln/logseq-encode-garden  (worktree .worktrees/nvim-orient-repo-and-path)` and the `f` row `Copy path in repository: pages/nvim.md`. `r` copies the repository's path without the worktree; `p` copies the full path with it.
		- `<leader>yy` prints the same lines and the branch as a message, for a Neovim without which-key.
		- Costs you: five keys to learn under one prefix. The popup appears about a fifth of a second after `<leader>y`, which-key's standard delay. `yp` stays as it is.
		- In a file outside any repository, such as `~/.config/nvim/init.lua`, the rows read `repository: none` and `p` still copies the full path. In a terminal or sidekick window, which has no file, the rows report the repository of Neovim's working folder.
		- Reply `keys`.
	- ### Add the group and a line at the top of every window
		- The same keys, plus a winbar: one line above each window that always reads, for example, `github.com/codekiln/dotfiles  chezmoi/dot_config/nvim/lua/config/keymaps.lua`. Nothing to press to see it.
		- Costs you: one row of every window, in split windows too, and a long path is cut when a window is narrow, as beside a sidekick pane. Not built or tried yet; the worker would show it to you in a Neovim before it merges.
		- Reply `bar`.
	- ### Change nothing and learn the built-in keys
		- `1<C-g>` to see the full path from home, `:LazyRoot` to see the root, `yp` to copy the full path.
		- Costs you: no key shows the repository apart from the path, none copies the path inside the repository, and `<C-g>` alone depends on where an agent started Neovim.
		- Reply `memorize`.
- ## Evidence
	- Sovereignty test from [[My/Principle/Own-the-System-Around-the-Models]]: the change is two files in [[My/Dotfiles]], plain Lua on Neovim's own API and one `git rev-parse` call. It reads nothing from an agent harness, so a buffer opened by Claude Code, Codex, Copilot or by hand answers the same, on each of the five platforms the dotfiles support. Without which-key the five keys still work and `<leader>yy` gives the view.
	- Key check, run on 2026-12-22 against your live config with LazyVim at 855de226: no Normal-mode mapping starts with `<leader>y`, and `<C-g>` is unmapped. A `y` prefix without the leader, such as `yr` beside your `yp`, is taken: [[nvim/Plugin/flash.nvim]] maps `r` after an operator to Remote Flash ([editor.lua, line 40](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/plugins/editor.lua#L40)), and `yf` is Vim's yank to a character.
	- The rows above are the output of the module below, run in `nvim --clean` 0.13.0 on those two files, on `~/.config/nvim/init.lua` and on a file in a folder that doesn't exist yet. The first call for a buffer took 10 ms.
	- which-key calls a function `desc` each time it reads it ([mappings.lua, line 274](https://github.com/folke/which-key.nvim/blob/3aab2147e74890957785941f0c1ad87d0a44c15a/lua/which-key/mappings.lua#L274)). Checked in your config: the same two rows read the dotfiles values in a dotfiles buffer and `none` after switching to `~/.config/nvim/init.lua`.
	- New file `chezmoi/dot_config/nvim/lua/config/where.lua`:
		- ~~~lua
		  -- Where the current buffer is: its repository, its path inside the repository and its full
		  -- path, each written from the home folder, and a copy of any of them.
		  local M = {}
		  
		  local function tilde(path)
		    return vim.fn.fnamemodify(path, ":~")
		  end
		  
		  -- The nearest folder that exists, so a new file in a folder not yet made still finds its repository.
		  local function existing_dir(path)
		    local dir = path
		    while dir and not vim.uv.fs_stat(dir) do
		      local parent = vim.fs.dirname(dir)
		      if parent == dir then
		        return nil
		      end
		      dir = parent
		    end
		    return dir
		  end
		  
		  local function find(buf, name)
		    local ret = {}
		    local dir
		    if name ~= "" and vim.bo[buf].buftype == "" then
		      -- The real path, so a file opened through a symlink reports the repository it lives in.
		      ret.file = vim.uv.fs_realpath(name) or vim.fs.normalize(name)
		      ret.full = tilde(ret.file)
		      dir = existing_dir(vim.fs.dirname(ret.file))
		    else
		      -- A terminal, a picker or an empty buffer has no file; report Neovim's working folder.
		      dir = vim.uv.cwd()
		    end
		    if not dir or vim.fn.executable("git") == 0 then
		      return ret
		    end
		    local out = vim
		      .system({
		        "git", "-C", dir, "rev-parse", "--path-format=absolute",
		        "--show-toplevel", "--git-common-dir", "--abbrev-ref", "HEAD",
		      }, { text = true })
		      :wait()
		    local lines = vim.split(vim.trim(out.stdout or ""), "\n")
		    if out.code ~= 0 and #lines < 2 then
		      return ret
		    end
		    local top, common = lines[1], lines[2]
		    if not top or top == "" or not common then
		      return ret
		    end
		    -- A worktree's files sit under its own top folder, but it belongs to the repository that
		    -- holds the shared .git folder. A submodule or a bare repository keeps its own top folder.
		    local repo = vim.fs.basename(common) == ".git" and vim.fs.dirname(common) or top
		    ret.repo = tilde(repo)
		    ret.branch = lines[3] ~= "" and lines[3] ~= "HEAD" and lines[3] or nil
		    if top ~= repo then
		      ret.worktree = vim.startswith(top, repo .. "/") and top:sub(#repo + 2) or tilde(top)
		    end
		    -- The name ghq lists the repository under, such as github.com/codekiln/dotfiles.
		    local ghq = vim.fs.normalize(vim.env.GHQ_ROOT or "~/ghq")
		    ghq = vim.uv.fs_realpath(ghq) or ghq
		    if vim.startswith(repo, ghq .. "/") then
		      ret.name = repo:sub(#ghq + 2)
		    end
		    if ret.file and vim.startswith(ret.file, top .. "/") then
		      ret.path = ret.file:sub(#top + 2)
		    end
		    return ret
		  end
		  
		  -- which-key reads one description per row each time it draws the popup, so one answer serves
		  -- a buffer for a second, and git runs once per popup.
		  local cache = {}
		  
		  ---@return { file?: string, full?: string, repo?: string, name?: string, worktree?: string, branch?: string, path?: string }
		  function M.info(buf)
		    buf = (buf == nil or buf == 0) and vim.api.nvim_get_current_buf() or buf
		    local name = vim.api.nvim_buf_get_name(buf)
		    local hit = cache[buf]
		    if not (hit and hit.name == name and vim.uv.now() - hit.at < 1000) then
		      hit = { name = name, at = vim.uv.now(), info = find(buf, name) }
		      cache[buf] = hit
		    end
		    return hit.info
		  end
		  
		  local labels = {
		    repo = "repository",
		    name = "repository name",
		    path = "path in repository",
		    full = "full path",
		  }
		  
		  -- What a which-key row or a message shows for one field.
		  function M.describe(field, buf)
		    local info = M.info(buf)
		    local value = info[field]
		    if not value then
		      return labels[field] .. ": none"
		    end
		    if field == "repo" and info.worktree then
		      value = value .. "  (worktree " .. info.worktree .. ")"
		    end
		    return labels[field] .. ": " .. value
		  end
		  
		  function M.show(buf)
		    local info = M.info(buf)
		    local lines = {}
		    for _, field in ipairs({ "repo", "path", "full" }) do
		      lines[#lines + 1] = M.describe(field, buf)
		    end
		    if info.branch then
		      lines[#lines + 1] = "branch: " .. info.branch
		    end
		    vim.notify(table.concat(lines, "\n"), vim.log.levels.INFO, { title = "Where" })
		  end
		  
		  function M.copy(field, buf)
		    local value = M.info(buf)[field]
		    if not value then
		      vim.notify("No " .. labels[field] .. " for this buffer", vim.log.levels.WARN)
		      return
		    end
		    -- The clipboard and the unnamed register, as `yp` in config/keymaps.lua does.
		    vim.fn.setreg("+", value)
		    vim.fn.setreg('"', value)
		    vim.notify("Copied " .. labels[field] .. ": " .. value, vim.log.levels.INFO)
		  end
		  
		  return M
		  ~~~
	- Added to `chezmoi/dot_config/nvim/lua/config/keymaps.lua`:
		- ~~~lua
		  -- `<leader>y`: where the buffer is. `yy` shows its repository, its path in the repository and
		  -- its full path; `yr`, `yf`, `yp` and `yn` copy one of them. With which-key, the popup after
		  -- `<leader>y` already shows each value beside its key. See lua/config/where.lua.
		  local function where(action, field)
		    return function()
		      require("config.where")[action](field)
		    end
		  end
		  vim.keymap.set("n", "<leader>yy", function() require("config.where").show() end, { desc = "Show Repository and Path" })
		  vim.keymap.set("n", "<leader>yr", where("copy", "repo"), { desc = "Copy Repository Path" })
		  vim.keymap.set("n", "<leader>yn", where("copy", "name"), { desc = "Copy Repository Name" })
		  vim.keymap.set("n", "<leader>yf", where("copy", "path"), { desc = "Copy File Path in Repository" })
		  vim.keymap.set("n", "<leader>yp", where("copy", "full"), { desc = "Copy Full Path" })
		  ~~~
	- Added to `chezmoi/dot_config/nvim/lua/plugins/which-key.lua`:
		- ~~~lua
		  -- Above `return`. which-key calls a function `desc` each time it draws the popup, so
		  -- each row shows the current buffer's value.
		  local function where(field)
		    return function()
		      return "Copy " .. require("config.where").describe(field)
		    end
		  end
		  
		  -- In `spec`, after the <leader>m group.
		  { "<leader>y", group = "where" },
		  { "<leader>yr", desc = where("repo") },
		  { "<leader>yn", desc = where("name") },
		  { "<leader>yf", desc = where("path") },
		  { "<leader>yp", desc = where("full") },
		  ~~~
	- Tests the dotfiles change would add, as `test/nvim-where.sh`, built like [test/nvim-git-save.sh](https://github.com/codekiln/dotfiles/blob/1e2e03d608651eec7c1fcf0405e52f2cfca06d5a/test/nvim-git-save.sh): `nvim --clean` against scratch repositories under a moved `HOME`, with `test/lib/pin-mise-dirs.sh` sourced and the sandbox under `~/.cache`.
		- A file in a repository under a scratch ghq root: `repo` starts with `~/`, `name` is the ghq name, `path` is the path from the top folder, whatever folder Neovim was started in.
		- A file in a worktree under `.worktrees/`: `repo` is the main repository, `worktree` is `.worktrees/<name>`, `path` leaves the worktree out, `full` keeps it.
		- A file reached through a symlink reports the repository it lives in.
		- A new file in a folder that doesn't exist yet still finds its repository.
		- A file outside git, a terminal buffer and an empty buffer: no error, `repo` is absent or the working folder's, and `<leader>yf` warns and leaves the registers alone.
		- A submodule keeps its own top folder as its repository.
		- Each of `<leader>yr`, `yn`, `yf` and `yp` sets the `+` and unnamed registers to the value; `<leader>yy` posts the lines.
		- The which-key rows change when the current buffer changes.
		- An OpenSpec spec `nvim-where` with a `Requirement: Platforms` scenario for each platform, all the same: plain Lua and git.
- ## My Decision
	- **Choice:**
	- **Reason:**
- ## Outcome
	-
