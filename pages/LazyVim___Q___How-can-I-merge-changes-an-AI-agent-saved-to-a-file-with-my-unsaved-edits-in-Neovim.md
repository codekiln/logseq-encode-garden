logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[tmux/Option/focus-events]], [[nvim/Plugin/sidekick.nvim]], [[LazyVim/Q/How-can-Neovim-show-outside-changes-to-a-file-as-they-happen-like-Logseq-VS-Code-JetBrains-and-Obsidian]]

- # How can I merge changes an AI agent saved to a file with my unsaved edits in [[nvim]]?
	- While editing a page in [[LazyVim]], [[Claude Code]] or [[Codex]] in another [[tmux]] window saves a change to the same file. On `:w` Neovim says "WARNING: The file has been changed since reading it!!! Do you really want to write to it (y/n)?". `y` overwrites the agent's change and `:e!` throws away mine. How can the two be merged the way Git merges, with a diff view where the edits overlap?
- ## [[AI Answer]]
	- **Short answer:** Neovim 0.12.6 has no built-in merge, and no maintained plugin was found that merges on reload. A `FileChangedShell` autocommand of about 70 lines does it: it keeps the text as last read or written as the base, runs `git merge-file` on base, buffer and disk, and puts the result in the buffer. Edits that don't overlap merge cleanly. Overlapping edits get Git's conflict markers, and the disk version opens beside the buffer in diff mode. Turn on [[tmux/Option/focus-events]] too, so the merge happens on returning to Neovim rather than at `:w`.
	- Facts below were read from the Neovim 0.12.6 help (`:help timestamp`, `:help FileChangedShell`, `:help v:fcs_choice`, `:help 'undoreload'`, `:help :DiffOrig`), LazyVim at `0fa4a847` and sidekick.nvim at `3d80a47`, and the recipe was tested in `nvim --clean --headless` on 2026-12-05.
	- ## Why Neovim asks
		- Neovim remembers each file's modification time, size and mode when it reads it. It compares them again only after a shell command, on `:checktime`, on `FocusGained`, and just before a write (`:help timestamp`).
		- When the file changed and the buffer has no unsaved edits, `'autoread'` (on by default) reloads it. When the buffer has unsaved edits, `:checktime` shows warning W12 and offers `[O]K`, `(L)oad File` and `Load File (a)nd Options`. Neither keeps both sets of changes.
		- The write check is the prompt in the question. The help suggests what to do about it: "you probably want to check if your changes to the file and the changes from the other person should be merged. Write the file under another name and check for differences" (`:help timestamp`, in `editing.txt`).
	- ## When LazyVim and sidekick.nvim check
		- LazyVim runs `checktime` on `FocusGained`, `TermClose` and `TermLeave`, in `lua/lazyvim/config/autocmds.lua`.
		- [[tmux/Option/focus-events]] is `off` on this Mac, so Neovim inside tmux never gets `FocusGained`. The first check after an agent saves is the `:w`, which is why the write prompt shows up and W12 does not. With `set -s focus-events on` in [[tmux/Config]], coming back to the Neovim window runs the check first. [dotfiles#314](https://github.com/codekiln/dotfiles/issues/314) tracks turning it on.
		- sidekick.nvim's `cli.watch` (on by default) watches the directory of every loaded buffer with `vim.uv.new_fs_event()` and runs `checktime` 100 ms after a file in it changes (`lua/sidekick/cli/watch.lua`). It turns the watch on when it starts a CLI as a Neovim terminal job and off when the last one closes (`lua/sidekick/cli/terminal.lua`), so an agent started by hand in another tmux window does not turn it on. It only runs `checktime`: a buffer with unsaved edits still gets W12.
	- ## Nothing is lost yet
		- `:e!` and `(L)oad File` can be undone. `'undoreload'` (default 10000) saves the whole buffer for undo before a reload of a file shorter than 10000 lines, so `u` brings the unsaved edits back. Tested: edit line 1, change line 3 on disk, `:e!` shows the disk version, `u` shows line 1 edited and line 3 as before.
		- That gives a manual merge with what is built in. Answer `n` at the write prompt, then open the disk version beside the buffer in diff mode. This is the `:DiffOrig` command from `:help :DiffOrig`, which Neovim documents but does not define:
			- ~~~vim
			  vert new | set buftype=nofile | read ++edit # | 0d_ | diffthis | wincmd p | diffthis
			  ~~~
		- `]c` and `[c` move between differences, `do` takes a hunk from the disk version, and `dp` sends one to it. When the buffer holds both sets of changes, `:w` and `y` write it.
	- ## A three-way merge on reload
		- Neovim gives no access to the text as it was last read, which is the base a three-way merge needs. [neovim/neovim#40457](https://github.com/neovim/neovim/issues/40457), opened 2026-06-27 and still open, asks for it. Until then a recipe has to keep its own copy of each buffer.
		- `FileChangedShell` replaces the W12 prompt when an autocommand handles it. `v:fcs_reason` is `conflict` when the file changed and the buffer has unsaved edits, and setting `v:fcs_choice` to `reload` makes Neovim load the disk version once the autocommand returns. `FileChangedShellPost` runs after that, and is where the merged text goes in.
		- Put this in `~/.config/nvim/lua/config/autocmds.lua`, which LazyVim loads:
			- ~~~lua
			  -- Three-way merge when a file changes on disk while the buffer has unsaved edits.
			  -- base = the text as last read or written, ours = the buffer, theirs = the file on disk.
			  local group = vim.api.nvim_create_augroup("three_way_reload", { clear = true })
			  
			  local function read(path)
			    local f = io.open(path, "rb")
			    if not f then return nil end
			    local s = f:read("*a")
			    f:close()
			    return s
			  end
			  
			  local function buf_text(buf)
			    local text = table.concat(vim.api.nvim_buf_get_lines(buf, 0, -1, false), "\n")
			    return vim.bo[buf].eol and text .. "\n" or text
			  end
			  
			  vim.api.nvim_create_autocmd({ "BufReadPost", "BufWritePost" }, {
			    group = group,
			    callback = function(ev) vim.b[ev.buf].disk_base = buf_text(ev.buf) end,
			  })
			  
			  vim.api.nvim_create_autocmd("FileChangedShell", {
			    group = group,
			    callback = function(ev)
			      local buf, base = ev.buf, vim.b[ev.buf].disk_base
			      if vim.v.fcs_reason ~= "conflict" or not base then
			        vim.v.fcs_choice = vim.bo[buf].modified and "ask" or "reload"
			        return
			      end
			      local theirs = read(ev.file)
			      if not theirs then
			        vim.v.fcs_choice = "ask"
			        return
			      end
			      local dir = vim.fn.tempname()
			      vim.fn.mkdir(dir, "p")
			      local files = { ours = buf_text(buf), base = base, theirs = theirs }
			      for name, text in pairs(files) do
			        local f = assert(io.open(dir .. "/" .. name, "wb"))
			        f:write(text)
			        f:close()
			      end
			      local r = vim.system({ "git", "merge-file", "-p", "--diff3",
			        "-L", "buffer", "-L", "base", "-L", "disk",
			        dir .. "/ours", dir .. "/base", dir .. "/theirs" }, { text = true }):wait()
			      vim.fn.delete(dir, "rf")
			      if r.code < 0 or r.code > 127 then
			        vim.v.fcs_choice = "ask"
			        return
			      end
			      vim.b[buf].pending_merge = { text = r.stdout, conflicts = r.code }
			      vim.v.fcs_choice = "reload" -- load the disk version; `u` brings back the buffer ('undoreload')
			    end,
			  })
			  
			  vim.api.nvim_create_autocmd("FileChangedShellPost", {
			    group = group,
			    callback = function(ev)
			      local m = vim.b[ev.buf].pending_merge
			      if not m then return end
			      vim.b[ev.buf].pending_merge = nil
			      local lines = vim.split(m.text, "\n", { plain = true })
			      if lines[#lines] == "" then table.remove(lines) end
			      vim.api.nvim_buf_set_lines(ev.buf, 0, -1, false, lines)
			      if m.conflicts > 0 then
			        vim.notify(("%d conflict(s) merging the disk change into %s; search for <<<<<<<")
			          :format(m.conflicts, vim.fn.fnamemodify(ev.file, ":~:.")), vim.log.levels.WARN)
			        -- Show the disk version beside the buffer in diff mode, as :DiffOrig does.
			        vim.schedule(function()
			          if vim.api.nvim_get_current_buf() ~= ev.buf then return end
			          vim.cmd("vert new | set buftype=nofile bufhidden=wipe | read ++edit # | 0d_ | diffthis | wincmd p | diffthis")
			        end)
			      else
			        vim.notify("Merged the disk change into " .. vim.fn.fnamemodify(ev.file, ":~:."))
			      end
			    end,
			  })
			  ~~~
		- **What it does:**
			- On every read and write it saves the buffer's text in `b:disk_base`. After a merge the base becomes the disk version, so a second agent edit merges against the right text.
			- On a conflict it writes base, buffer and disk to temporary files and runs `git merge-file -p --diff3`. Exit code 0 means a clean merge, and a positive code is the number of conflicts.
			- It reloads the disk version and then replaces it with the merged text, so the buffer stays modified and Neovim's stored time now matches the file. The next `:w` writes the merge without the prompt. `u` goes back to the buffer as it was before the merge.
			- With conflicts, the buffer holds `<<<<<<< buffer`, `||||||| base`, `=======` and `>>>>>>> disk` blocks around each overlap, everything else is merged, and the disk version opens on the left in diff mode.
			- Buffers with no saved base, deleted files and changes of mode only fall back to Neovim's own prompt.
		- **Tested** in `nvim --clean --headless` with Neovim 0.12.6 and git 2.56.1:
			- Line 1 edited in the buffer and line 5 changed on disk, then `:checktime`: the buffer held both, and `:w` wrote both with no prompt.
			- Line 2 changed differently in both: one conflict block with the base line in the middle, and a second window with the disk version.
		- **What it does not cover:**
			- The merge runs on a check. With [[tmux/Option/focus-events]] off and no sidekick watch, the first check is still the write prompt. Answer `n`, run `:checktime`, then `:w`.
			- Checking from a `BufWritePre` autocommand with `nested = true` does merge before the write, but an error there does not stop the write in Neovim 0.12.6, so conflict markers would land on disk where the agent reads them. Leaving the write prompt in place is safer.
			- A conflict leaves markers in the buffer until they are resolved by hand. Writing them saves them to the file, as `git merge` does in a working tree.
	- ## Plugins checked
		- None of these merges on reload:
			- [Bleksak/diffthis.nvim](https://github.com/Bleksak/diffthis.nvim): a key toggles a diff of the buffer against the file. Toggling back saves the left side and writes conflict markers with `git merge-file` for anything unresolved. 16 stars, last push 2024-05-22.
			- [micampe/autoread-diff.nvim](https://codeberg.org/micampe/autoread-diff.nvim): after `'autoread'` reloads a buffer that had no unsaved edits, it highlights what the outside change did. It keeps a copy of every buffer for the reason in the Neovim issue above. Created 2026-06-25.
			- [[nvim/Plugin/claudecode.nvim]] shows each Claude Code edit as a diff to accept before it is written, which avoids the clash for Claude Code only.
