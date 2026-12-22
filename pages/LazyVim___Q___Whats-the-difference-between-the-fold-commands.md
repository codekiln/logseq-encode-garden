logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[vim/Keyshort/Fold]], [[LazyVim/Q/Why-doesnt-the-keymaps-picker-find-the-fold-commands]]

- # What's the difference between the fold commands `zR`, `zM`, `zA`, `zO`, `zC`, `za`, `zo` and `zc` in a [[Logseq]] page in [[LazyVim]]?
	- Asked [[2026-12-21 Mon]], after `fold` in the keymaps picker (`<Space>sk`) listed all eight with the same description, "Fold, and write collapsed:: to the page as Logseq does", from [[Person/codekiln/GitHub/logseq-gardener]] v0.0.159.
	- ## [[AI Answer]]
		- **Short answer:** they are Vim's own fold commands, and they differ on two axes. Lower case acts on one fold under the cursor, upper case on every fold inside it, and `zM` and `zR` on the whole window. `c` closes, `o` opens, `a` toggles. lsg runs each one unchanged, then writes `collapsed::` on the page so it matches the folds, as Logseq does when you click a bullet's arrow.
		- [[Answer/Official]] from Neovim 0.13's `:help fold-commands` (`runtime/doc/fold.txt`), and from lsg's `lua/lsg/fold.lua` at v0.0.159:
			- | Key  | In Vim             | Reach                                                      | What lsg writes to the page                                  |
			  | ---- | ------------------ | ---------------------------------------------------------- | ------------------------------------------------------------ |
			  | `zc` | Close one fold     | The fold under the cursor; a count closes that many levels | `collapsed:: true` on that block                             |
			  | `zo` | Open one fold      | The fold under the cursor; a count opens that many levels  | Removes `collapsed::` from that block                        |
			  | `za` | Toggle one fold    | One level: open if closed, close if open                   | Either of the two above                                      |
			  | `zC` | Close recursively  | The fold under the cursor and every fold inside it         | `collapsed:: true` on the outer block only                   |
			  | `zO` | Open recursively   | The fold under the cursor and every fold inside it         | Removes `collapsed::` from the block and all its descendants |
			  | `zA` | Toggle recursively | `zO` on a closed fold, `zC` on an open one                 | As `zO` or `zC`                                              |
			  | `zM` | Close all          | The whole window: sets `foldlevel` to 0                    | `collapsed:: true` on each top-level block with children     |
			  | `zR` | Open all           | The whole window: sets `foldlevel` to the deepest level    | Removes `collapsed::` from every block with children         |
		- **What lsg adds to each key.** In a garden page, lsg maps the eight keys in the buffer. Each waits up to a second for the server's folding answer for the text as it is now, runs Neovim's own key with its count (`normal! <count><key>`), then walks the whole page: every block with children whose fold it can see gets `collapsed:: true` when the fold is closed and loses `collapsed::` when it is open. So any of the eight can change the page, and a key also writes a fold you changed some other way, such as a click in the fold column, the next time you press it.
		- **Why `zC` and `zM` mark only the outer blocks.** A block hidden inside its parent's closed fold shows no fold of its own, so lsg leaves its line as it was. Vim still closed it: after `zC`, `zo` on the outer block shows its children folded, and that `zo` writes `collapsed:: true` on each of them. The page then matches Logseq, where each block keeps its own `collapsed::` when its parent opens.
		- **Fold keys lsg leaves alone:** `zm`, `zr`, `zv`, `zx`, `zn`, `zN` and `zi` change folds without touching the page until one of the eight runs.
		- **One description for eight keys.** Yes, lsg should give each key its own: the picker cuts the shared text before anything that tells the keys apart, and it replaces [[nvim/Plugin/which-key.nvim]]'s own names in the `z` popup. That is already filed as [logseq-gardener#1344 · Give each fold key its own description, so the keymaps picker tells them apart](https://github.com/codekiln/logseq-gardener/issues/1344), and [logseq-gardener#1367 · give each fold key its own description](https://github.com/codekiln/logseq-gardener/pull/1367) is open with descriptions such as `Close folds recursively (writes collapsed::)`.
		- When a `collapsed:: true` block shows open after the page reloads, see [[LazyVim/Q/Why-doesnt-a-collapsed-block-fold-after-the-page-reloads]].
