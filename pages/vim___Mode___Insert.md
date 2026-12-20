- # Insert mode
	- In Insert mode the text you type goes into the buffer, and Vim shows `-- INSERT --` at the bottom of the window when `'showmode'` is on. Source: Neovim's `:h vim-modes` and `:h Insert-mode` (`insert.txt`), Nvim 0.13.
- ## Enter it from Normal mode
	- `:h inserting` lists the commands. Each takes a count, and `.` repeats it.
	- | Key | Starts inserting |
	  |-----|------------------|
	  | `i` | before the cursor |
	  | `a` | after the cursor |
	  | `I` | before the first non-blank character of the line |
	  | `A` | at the end of the line |
	  | `gI` | in column 1 |
	  | `gi` | where Insert mode last stopped in this buffer, the `'^` mark |
	  | `o` | on a new line below |
	  | `O` | on a new line above |
- ## Leave it
	- [[⎋]] or `CTRL-[` ends Insert mode and returns to Normal mode (`:h i_<Esc>`). `CTRL-C` does too, but skips abbreviations and the `InsertLeave` event (`:h i_CTRL-C`).
	- `CTRL-O` runs one Normal-mode command and comes back to Insert mode (`:h i_CTRL-O`).
- ## Keys with a meaning in Insert mode
	- `:h ins-special-keys` lists them. Any other key inserts its character, and `CTRL-V` before a special key inserts it literally.
	- | Key | Does |
	  |-----|------|
	  | [[⇥]] or `CTRL-I` | inserts a tab, or spaces when `'expandtab'` is on (`:h i_<Tab>`, `:h ins-expandtab`) |
	  | `CTRL-T` | adds one `'shiftwidth'` of indent to the start of the line (`:h i_CTRL-T`) |
	  | `CTRL-D` | removes one `'shiftwidth'` of indent from the start of the line (`:h i_CTRL-D`) |
	  | `CTRL-W` | deletes the word before the cursor (`:h i_CTRL-W`) |
	  | `CTRL-U` | deletes what was typed on this line since Insert mode began (`:h i_CTRL-U`) |
	  | `CTRL-R {register}` | inserts a register, such as `"` for the last yank or `+` for the clipboard (`:h i_CTRL-R`) |
	  | `CTRL-A` | inserts the text inserted last time (`:h i_CTRL-A`) |
	  | `CTRL-N`, `CTRL-P` | complete the word from the next or previous match (`:h i_CTRL-N`) |
	  | `CTRL-X` | starts a completion sub-mode, such as `CTRL-X CTRL-F` for file names (`:h ins-completion`) |
	  | `CTRL-K {char1} {char2}` | enters a digraph (`:h i_CTRL-K`) |
	- Arrow keys, Home and End move the cursor without leaving Insert mode; each one starts a new undoable change (`:h ins-special-special`).
- ## Indenting a Logseq block in Insert mode
	- Vim's own [[⇥]] inserts one tab at the cursor, and `CTRL-T` and `CTRL-D` indent only the current line.
	- In a Logseq graph buffer, [[lsg]]'s Neovim plugin maps [[⇥]] and [[⇧]] + [[⇥]] in Insert mode to move the cursor's block with its children one level in or out, as [[Logseq]] does while editing a block. An active snippet keeps [[⇥]] for its next field.
	- Normal mode has no such key yet: [codekiln/logseq-gardener#1295 Indent and outdent a block with Tab and Shift+Tab in normal mode](https://github.com/codekiln/logseq-gardener/issues/1295).
- ## Related
	- [[vim/Keyshort/Indent]] for `>>`, `<<` and `=` in Normal and Visual mode.
	- Replace mode is Insert mode that types over existing characters, entered with `R` (`:h Replace-mode`).
