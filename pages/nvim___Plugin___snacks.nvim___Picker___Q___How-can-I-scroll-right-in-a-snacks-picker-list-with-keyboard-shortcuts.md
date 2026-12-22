logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/How-can-I-see-recent-messages-in-LazyVim-without-the-path-getting-cut-off-like-with-pwd]], [[nvim/Plugin/noice.nvim]]

- # How can I scroll right in a [[nvim/Plugin/snacks.nvim/Picker]] list with keyboard shortcuts?
	- I asked this about the `Noice` window that `<leader>snt` opens, where long messages are cut off at the right edge of the list.
	- Filed under the picker because the window is a [[nvim/Plugin/snacks.nvim/Picker]]: [[nvim/Plugin/noice.nvim]] only supplies the rows and the preview, and snacks draws the list and owns its keys. The answer holds for every snacks picker, such as `Files` or `Grep`.
	- ## [[AI Answer]]
		- **Short answer:** move the cursor into the list window and use Vim's own horizontal scroll keys. Press `<Esc>` then `/` to get there, then `zL` to scroll right half a screen, `zH` to scroll back, `$` to jump to the end of the line and `0` to return.
		- **Steps**
			- 1. The picker opens with the cursor in the input, in Insert mode. `<Esc>` puts the input in Normal mode, and `/` (`toggle_focus`) moves the cursor to the list.
				- `<a-w>` (`cycle_win`) also works, but it goes input → preview → list, so it takes two presses.
			- 2. In the list: `zl` / `zh` scroll one column, `zL` / `zH` half a screen, `30zl` thirty columns, `$` to the end of the line, `0` back to the start. Every row scrolls together.
			- 3. `j` or `k` moves to another row and puts the view back at column 0, so scroll again after you move.
		- **Other ways to read a long row**
			- The preview pane below the list already shows the selected message in full, wrapped. `<c-f>` / `<c-b>` scroll it.
			- `<a-m>` (`toggle_maximize`) makes the picker fill the screen, which shows more of each row without scrolling.
			- `<CR>` on a Noice row yanks the whole message and closes the picker, since noice's source sets `confirm = { "yank", "close" }`.
		- **Why it is cut off and why `zl` works**
			- snacks writes each item's full text into the list buffer and sets `wrap = false` on the list window, which is a minimal floating window. Neovim clips what doesn't fit, so the rest of the line is there to scroll to.
			- The picker has no action of its own for scrolling sideways, and none of its default keys are bound to one. `zl`, `zL` and `$` are plain Normal-mode commands that still work because the list window is an ordinary window.
			- The list redraws from column 0 when the selection moves, which is why `j` and `k` undo the scroll.
		- **Optional config change: wrap the list instead**
			- Setting `wrap = true` on the list window shows each long row on several lines, so nothing is cut off. For the Noice picker only, rebind `<leader>snt` in a plugin spec such as `lua/plugins/noice.lua`; its `open()` call is the one tested here:
				- ~~~lua
				  {
				    "folke/noice.nvim",
				    keys = {
				      {
				        "<leader>snt",
				        function()
				          require("noice.integrations.snacks").open({ win = { list = { wo = { wrap = true } } } })
				        end,
				        desc = "Noice Picker (wrapped)",
				      },
				    },
				  }
				  ~~~
			- Trade-off: with 30 long messages the list showed about six messages in 18 rows, and the bottom message was clipped with `…`, because snacks counts one screen line per item. Putting it under `picker.win.list.wo` instead would wrap every picker's list, including `Files` and `Grep`, where short rows gain nothing from it.
		- **How this was checked:** read `lua/snacks/picker/config/defaults.lua` (list keys and `cycle_win`), `lua/snacks/picker/core/list.lua` (window options and redraw), `lua/snacks/picker/actions.lua` (`cycle_win` order) and noice's `lua/noice/integrations/snacks.lua`. Then tested in a fresh Neovim with this LazyVim config: a 204-character message, `<leader>snt`'s `:Noice pick`, and each key above. snacks.nvim `c3c86b1f`, noice.nvim `7bfd942`, Neovim 0.13.0.
		- Sources: [snacks.nvim picker docs](https://github.com/folke/snacks.nvim/blob/main/docs/picker.md), [Neovim `scroll-horizontal`](https://neovim.io/doc/user/scroll.html#scroll-horizontal).
