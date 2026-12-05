logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/How-can-LazyVim-save-buffers-automatically-so-a-buffer-rarely-holds-unsaved-changes]], [[nvim/Plugin/sidekick.nvim]], [[LazyVim/Q/How-can-Neovim-show-outside-changes-to-a-file-as-they-happen-like-Logseq-VS-Code-JetBrains-and-Obsidian]]

- # How can [[nvim]] reload a file the moment an AI agent changes it on disk, without `:checktime`?
	- [[Claude Code]] and [[Codex]] run in other [[tmux]] windows, started through [[nvim/Plugin/sidekick.nvim]], and edit the files open in [[LazyVim]]. Other editors show what is on disk as soon as it changes. Neovim keeps showing the old text until a `:checktime`, a write, or a return to its window.
- ## [[AI Answer]]
	- **Short answer:** Neovim 0.12.6 has no file watcher of its own, but `vim.uv.new_fs_event()` can watch the folder of each open file and run `checktime` when something in it changes. sidekick.nvim already does this in `lua/sidekick/cli/watch.lua`, and calling `require("sidekick.cli.watch").enable()` turns it on with no CLI running inside Neovim. A watcher of about 40 lines in one's own config does the same without depending on a sidekick module that isn't documented. Either way only buffers without unsaved changes reload. A buffer with unsaved changes gets warning W12 instead, which the recipe in [[LazyVim/Q/How-can-I-merge-changes-an-AI-agent-saved-to-a-file-with-my-unsaved-edits-in-Neovim]] turns into a merge.
	- Checked against the Neovim 0.12.6 help, LazyVim at `0fa4a847`, sidekick.nvim at `3d80a47` and the libuv source, and tested in `nvim --clean --headless` on 2026-12-05.
	- ## When Neovim checks
		- Neovim compares a file's time and size with what it read only after a shell command, on `:checktime`, on `FocusGained`, and just before a write (`:help timestamp`). `'autoread'` is on by default, so a check reloads a buffer that has no unsaved changes.
		- LazyVim adds a `checktime` on `FocusGained`, `TermClose` and `TermLeave` (`lua/lazyvim/config/autocmds.lua`).
		- `FocusGained` reaches Neovim inside tmux only when [[tmux/Option/focus-events]] is on. It was `off`, so going back to the Neovim window ran no check. [dotfiles#314](https://github.com/codekiln/dotfiles/issues/314) turns it on. That checks on returning to the window, but not while Neovim stays in view beside the agent.
	- ## sidekick.nvim's watcher
		- `watch.lua` keeps one `vim.uv.new_fs_event()` for each folder that holds a loaded, listed file buffer, and updates the set on `BufAdd`, `BufDelete`, `BufWipeout` and `BufReadPost`. A change to any file in a watched folder runs `checktime` once 100 ms pass with no further change.
		- The `cli.watch` option is on by default, but sidekick calls `enable()` only after starting a CLI as a Neovim terminal job (`lua/sidekick/cli/terminal.lua`, line 316). With `mux.enabled = true` and `create = "window"` in `~/.config/nvim/lua/plugins/sidekick.lua`, each CLI runs in a tmux window and the watcher never starts.
		- To turn it on always, add a `config` function to the same spec in `~/.config/nvim/lua/plugins/sidekick.lua`. LazyVim's sidekick extra defines none for this plugin, so nothing is replaced:
			- ~~~lua
			  {
			    "folke/sidekick.nvim",
			    opts = { --[[ as before ]] },
			    config = function(_, opts)
			      require("sidekick").setup(opts)
			      -- Watch the folders of open files even when the CLIs run in tmux windows.
			      require("sidekick.cli.watch").enable()
			    end,
			  },
			  ~~~
		- **Safe at startup?** Yes, from reading the code. `enable()` returns at once if the watcher is already on, creates the `sidekick.watch` autocommand group, and calls `update()`, which is debounced and only reads buffer names and runs `fs_stat`. It loads `sidekick.util` and `sidekick.config` and starts no CLI. Tested: after `enable()`, a file replaced by renaming a new file over it reloaded, and a buffer with unsaved changes got W12 and kept them.
		- **Caveats:**
			- `sidekick.cli.watch` is not in sidekick's README or help; only the `cli.watch` option is. An update can rename or change it without notice.
			- When the last sidekick terminal job closes, `terminal.lua` (line 458) calls `disable()`. Starting and closing a CLI in a Neovim terminal, which happens outside tmux where `create = "window"` falls back to a terminal, turns the watcher off until Neovim restarts.
	- ## A watcher in one's own config
		- The same approach with no dependency, in `~/.config/nvim/lua/config/autocmds.lua`:
			- ~~~lua
			  -- Reload buffers when their files change on disk, without waiting for focus or :checktime.
			  -- One fs_event per folder of open files; a folder watch survives saves that rename a new file into place.
			  local watches = {} ---@type table<string, uv.uv_fs_event_t>
			  local timer = assert(vim.uv.new_timer())
			  
			  local function checktime()
			    -- Debounce 100 ms, and leave the libuv callback before calling Neovim (:help lua-loop-callbacks).
			    timer:start(100, 0, vim.schedule_wrap(function()
			      if vim.fn.getcmdwintype() == "" then vim.cmd("silent! checktime") end
			    end))
			  end
			  
			  local function update()
			    local dirs = {}
			    for _, buf in ipairs(vim.api.nvim_list_bufs()) do
			      local name = vim.api.nvim_buf_get_name(buf)
			      if vim.api.nvim_buf_is_loaded(buf) and vim.bo[buf].buftype == "" and name ~= "" and vim.uv.fs_stat(name) then
			        dirs[vim.fs.dirname(name)] = true
			      end
			    end
			    for dir in pairs(dirs) do
			      if not watches[dir] then
			        local w = assert(vim.uv.new_fs_event())
			        if w:start(dir, {}, function(err, file) if not err and file then checktime() end end) then
			          watches[dir] = w
			        else
			          w:close()
			        end
			      end
			    end
			    for dir, w in pairs(watches) do
			      if not dirs[dir] then
			        w:close()
			        watches[dir] = nil
			      end
			    end
			  end
			  
			  vim.api.nvim_create_autocmd({ "BufReadPost", "BufWritePost", "BufDelete", "BufWipeout" }, {
			    group = vim.api.nvim_create_augroup("watch_disk", { clear = true }),
			    callback = function() vim.schedule(update) end,
			  })
			  ~~~
		- Tested in `nvim --clean --headless`: a file replaced by renaming a new file over it, and the same file written in place, both reloaded within the debounce.
		- Use this or sidekick's watcher, not both. Two watchers only mean two `checktime` calls.
	- ## Limits of `fs_event` on macOS
		- libuv watches a folder with FSEvents and a single file with kqueue on an open file descriptor. In `uv_fs_event_start` in `src/unix/kqueue.c` a file falls back to kqueue because "FSEvents works only with directories".
		- A watch on the file itself stays on the file it opened. When a program saves by writing a new file and renaming it over the old one, the watch reports one `rename` and then nothing more. Tested on this Mac: after a rename over the file, a later write in place gave no event. The example in `:help watch-file` restarts its watch on every event for this reason. Watching the folder avoids the problem, which is why both watchers above do that.
		- A folder watch does not include subfolders. The `recursive` flag works only on macOS and Windows, and `watch_entry` and `stat` are not implemented on any backend ([libuv fs_event docs](https://github.com/libuv/libuv/blob/v1.x/docs/src/fs_event.rst)).
		- A change to a file in a watched folder that isn't open in Neovim also runs `checktime`. That costs a stat of each buffer's file and reloads nothing.
	- ## Buffers with unsaved changes
		- A check never reloads a buffer with unsaved changes. It shows W12, "File ... has changed and the buffer was changed in Vim as well", and asks whether to keep the buffer or load the file (`:help W12`). With a watcher this prompt can appear in the middle of typing, the moment the agent saves.
		- `FileChangedShell` replaces the prompt when an autocommand handles it (`:help FileChangedShell`). The merge question uses it to run a three-way merge with `git merge-file`: [[LazyVim/Q/How-can-I-merge-changes-an-AI-agent-saved-to-a-file-with-my-unsaved-edits-in-Neovim]].
		- Saving often keeps buffers free of unsaved changes most of the time: [[LazyVim/Q/How-can-LazyVim-save-buffers-automatically-so-a-buffer-rarely-holds-unsaved-changes]].
	- ## Plugins checked
		- None of these is a better choice than the two watchers above:
			- [diegok/live-autoread.nvim](https://github.com/diegok/live-autoread.nvim): watches with libuv and runs `checktime` for buffers visible in the current tab page, handles saves that rename a file into place, and warns rather than reloading a buffer with unsaved changes. 2 stars, last push 2025-12-28, not archived.
			- [manuuurino/autoread.nvim](https://github.com/manuuurino/autoread.nvim): no watcher; it runs `checktime` on a timer, every 500 ms by default. 7 stars, last push 2026-01-10, not archived.
			- [rktjmp/fwatch.nvim](https://github.com/rktjmp/fwatch.nvim): a library for running a command when a file changes. Last push 2022-07-04.
