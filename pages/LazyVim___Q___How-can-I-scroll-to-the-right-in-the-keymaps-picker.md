logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/Why-doesnt-the-keymaps-picker-find-the-fold-commands]], [[vim/Keyshort/Fold]]

- # How can I scroll to the right in the [[nvim/Plugin/snacks.nvim/UI/Keymaps-Picker]] to see the difference between the names of these commands?
	- Asked [[2026-12-20 Sun]] after searching `fold` in `<leader>sk`: eight logseq-gardener keymaps, `zR`, `zM`, `zA`, `zO`, `zC`, `za`, `zo` and `zc`, all cut off at "Fold, and write collapsed:: to t".
	- ## [[AI Answer]]
		- **Short answer:** you can scroll the list sideways, but here it shows nothing new. All eight keymaps have the same description, "Fold, and write collapsed:: to the page as Logseq does", because logseq-gardener sets them in one loop. Only the key column differs. [codekiln/logseq-gardener#1344](https://github.com/codekiln/logseq-gardener/issues/1344) asks for a description of its own for each key.
		- **What each key does** — logseq-gardener runs Neovim's own fold command for each key, then writes `collapsed::` to the page. From `:help fold-commands`:
			- `zc` closes the fold under the cursor, `zo` opens it, and `za` toggles it.
			- `zC`, `zO` and `zA` do the same to every fold nested under the cursor.
			- `zM` closes all folds, and `zR` opens all folds.
		- **Scrolling the list sideways** — the list window has `wrap` off, and each row holds the whole description, so Neovim's own sideways-scroll keys work once the cursor is in the list. Neither snacks.nvim nor LazyVim binds a key for it.
			- `<Esc>` leaves insert mode in the search box, then `/` moves to the list. Pressing `<a-w>` twice also gets there.
			- `zL` scrolls half a screen right and `zH` half a screen left. `zl` and `zh` move one column.
			- `i` returns to the search box. Typing a new search scrolls the list back to the left edge.
		- **Other ways to see more**
			- `<a-m>` maximizes the picker to the full screen, and pressing it again puts it back. It gives the most extra width in one key.
			- `<a-p>` hides or shows the preview. It widens the list only in the side-by-side layout, which snacks uses when Neovim is at least 120 columns wide. Below that, the preview sits under the list, so hiding it gives the list more rows but no more width.
			- `<a-d>` opens the selected keymap's full record, including its whole `desc`.
			- `<c-w>K` or `<c-w>J` moves the picker to a full-width panel at the top or the bottom of the screen.
			- The preview shows where the keymap was defined. For keys set in a loop, it shows the loop, so it doesn't tell them apart either.
		- **Why a wider picker doesn't help** — a wider picker shows nothing new here, because the text is the same all the way to its end. The fix belongs in logseq-gardener's descriptions. [codekiln/logseq-gardener#1193](https://github.com/codekiln/logseq-gardener/issues/1193) asks for one leading word on every logseq-gardener description, and the two changes fit together.
		- **Sources**, read in the installed plugins on 2026-12-20:
			- [snacks.nvim `lua/snacks/picker/config/defaults.lua` lines 238–328](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/config/defaults.lua#L238-L328) are the input and list keys: `<a-m>`, `<a-p>`, `<a-w>`, `<a-d>`, `/`, `<c-w>K` and `<c-w>J`. None of them is a sideways scroll.
			- [snacks.nvim `lua/snacks/win.lua` line 145](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/win.lua#L145) turns `wrap` off for snacks windows. [`lua/snacks/picker/core/list.lua` lines 568–572](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/core/list.lua#L568-L572) scrolls back to the left edge whenever the results change.
			- [snacks.nvim `lua/snacks/picker/config/layouts.lua`](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/config/layouts.lua) has the `default` and `vertical` layouts, and [`defaults.lua` lines 124–129](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/picker/config/defaults.lua#L124-L129) switch between them at 120 columns.
			- [logseq-gardener `lua/lsg/fold.lua` lines 114–124](https://github.com/codekiln/logseq-gardener/blob/e3560ceb2bbaa10c890550e4449691d5e440cb4f/lua/lsg/fold.lua#L114-L124) sets the eight keys in one loop with one description.
			- A test in headless Neovim confirmed that `zL` scrolls the list window right by half its width.
