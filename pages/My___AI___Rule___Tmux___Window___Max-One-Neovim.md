see-also:: [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]], [[My/AI/Rule/Reload-My-Neovim-After-You-Change-a-File]], [[My/Pref/Dev/Tool/tmux/Basic Prefs]]

- I almost never want more than one [[nvim]] instance in a [[tmux/Window]]. An agent that wants to show me a file opens it in the Neovim already in its window, and starts a new Neovim pane only when the window has none.
- # Why
	- I read and act on what an agent shows me in the Neovim beside it. A second Neovim splits the window into narrower panes, hides which one is mine, and leaves a stray instance for me to close.
	- Agents keep opening a second Neovim beside mine. Each time costs me the same cleanup.
- # How agents do it
	- Look before splitting: list the window's panes and find any Neovim in them, whatever started it.
		- Every Neovim server answers `nvim --server <socket> --remote-expr '$TMUX_PANE'` with the [[tmux/Pane]] it runs in. Asking each socket under `$XDG_RUNTIME_DIR/nvim.*` finds the window's Neovim even after a `:restart`, when the server has left the pane's process tree.
		- Open the file there with `nvim --server <socket> --remote <file>`, which keeps any unsaved buffer open.
	- The global mise tasks `tmux:show-page` and `tmux:ai-lazyvim` in my dotfiles do this lookup, so an agent that uses them gets it for free.
	- When the window has more than one Neovim, use the one that had focus last, and close none of them.
	- After renaming a file that the window's Neovim has open, rename its buffer there too, so I have one buffer under the new name, not one for each name. The window and the cursor stay where they were.
		- Only when the buffer has no unsaved changes:
			- ~~~lua
			  local old, new = _A[1], _A[2]
			  local b = vim.fn.bufnr(old)
			  if b > 0 and not vim.bo[b].modified then
			    vim.api.nvim_buf_set_name(b, new)
			    vim.api.nvim_buf_call(b, function() vim.cmd("silent! edit!") end)
			    -- Renaming leaves an unlisted buffer on the old name; remove it.
			    local left = vim.fn.bufnr(old)
			    if left > 0 and left ~= b then vim.api.nvim_buf_delete(left, { force = true }) end
			  end
			  ~~~
		- Send it through `nvim --server <socket> --remote-expr`, as the first argument of `luaeval()` with `[old, new]` as the second, which the chunk reads as `_A`.
	- After deleting a file that the window's Neovim has open, wipe its buffer with `:bwipeout`, unless it has unsaved changes.
	- After changing a file that any Neovim has open, reload it there, per [[My/AI/Rule/Reload-My-Neovim-After-You-Change-a-File]].
- # The exception
	- A second Neovim is fine when I ask for one, such as two files side by side in separate instances.
