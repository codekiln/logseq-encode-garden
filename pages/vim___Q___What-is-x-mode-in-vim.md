logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/Why-doesnt-the-keymaps-picker-find-the-fold-commands]], [[lsg/Q/Is-there-a-way-to-scope-the-Keymaps-picker-to-just-the-keymaps-for-lsg]]

- # What is `x` mode in [[vim]]?
	- Asked [[2026-12-21 Mon]] after searching "move line up" in the [[LazyVim]] keymaps picker (`<Space>sk`), which listed lsg's `<M-k>` three times: mode `n` "Move block up", mode `i` "Move block up" and mode `x` "Move blocks up".
	- ## [[AI Answer]]
		- [[Answer/Official]] from Neovim's `:help map-modes`, `:help mapmode-x` (`map.txt`) and `:help Select-mode-mapping` (`visual.txt`), Nvim 0.13; also online at [Neovim map.txt](https://neovim.io/doc/user/map.html#%3Amap-modes).
		- **Short answer:** `x` is **Visual mode only**: charwise `v`, linewise `V` and blockwise `CTRL-V`. A keymap with mode `x` fires while text is highlighted, and not in Select mode. The letter comes from the map command that defines it, `:xmap`, or `vim.keymap.set("x", …)` in Lua.
		- **The mode letters the picker shows** — each row's letter is the mode the mapping was defined for, from the map-overview table in `:help map-modes`:
			- | Letter | Map command | Fires in |
			  |--------|-------------|----------|
			  | `n` | `:nmap` | Normal |
			  | `i` | `:imap` | Insert (and Replace) |
			  | `x` | `:xmap` | Visual only |
			  | `s` | `:smap` | Select only |
			  | `v` | `:vmap` | Visual **and** Select |
			  | `o` | `:omap` | Operator-pending, after `d`, `y`, `c` and so on |
			  | `c` | `:cmap` | Command-line, typing a `:` or `/` command |
			  | `t` | `:tmap` | Terminal, typing in a `:terminal` buffer |
		- **Visual mode versus Select mode** — Select mode looks like Visual mode but works like selecting text in a Windows editor: typing a printable character replaces the selection, and the status line reads `-- SELECT --` (`:help Select-mode`). Snippet expansion uses it, which is why the picker shows `<Tab>` "vim.snippet.jump" in modes `s` and `i`: Tab jumps to the next placeholder, and the placeholder sits selected in Select mode so typing overwrites it.
		- **Why plugins prefer `x` over `v`** — a `v` mapping also fires in Select mode, where Vim switches to Visual mode to run it (`:help Select-mode-mapping`). Map a printable key with `v` and typing that letter over a snippet placeholder runs the mapping instead of replacing the text. `:help mapmode-x` says so: *"Mapping a printable character in Select mode may confuse the user. It's better to explicitly use :xmap and :smap for printable characters."* `x` is the safe default for anything that acts on a highlighted selection. LazyVim's own `<A-k>` "Move Up" still uses `v` ([lazyvim/config/keymaps.lua](https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/config/keymaps.lua)); with a non-printable key the overlap rarely matters.
		- **Why lsg maps `<M-k>` in `x` mode** — in [logseq-gardener's lua/lsg/outline.lua](https://github.com/codekiln/logseq-gardener/blob/71d290cb/lua/lsg/outline.lua#L751-L800), `<A-k>` and `<A-j>` move a block with its children past the block above or below, as Logseq's `mod+shift+up` and `mod+shift+down` do. Each key gets three mappings, the three rows the picker showed:
			- `n` at line 759, "Move block up": moves the block under the cursor, repeating for a count.
			- `i` at line 770, "Move block up": the same while typing, without leaving Insert mode.
			- `x` at line 776, "Move blocks up": moves **every block the selection touches**, then reselects them so the selection follows. Hence the plural. On lines that are not blocks, such as inside a code fence, it falls back to LazyVim's line move.
		- `<M-k>` and `<A-k>` name the same key, Alt+k; the picker prints the `M-` form.
