logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[vim/Keyshort/Move by Line Number]], [[vim/Q/How can I configure (neo-)vim so that by default it wraps in a way that takes word boundaries into account, rather than splitting words in the middle?]]

- # In [[LazyVim]], `j` moves down a visual line like `gj`. How do I move down a logical line?
	- Asked [[2026-12-21 Mon]]: "in lazyvim, j is mapped to something like gj, right where it goes down a visual line? how can I go down a logical line?"
	- ## Cards
		- [[LazyVim/Keyshort/Move-by-Display-Line]]: a bare `j` or `k` moves one screen row.
		- [[vim/Keyshort/Move-by-Logical-Line]]: `<C-n>`, `1j`, `+` and `<CR>` go down a buffer line; `<C-p>`, `1k` and `-` go up.
	- ## [[AI Answer]]
		- **Short answer:** yes, but only when you give no count. Any count makes `j` logical, so `1j` goes down one buffer line and `5j` five. Unmapped keys that always move by logical line are `+` or `<CR>` (down, to the first non-blank) and `<C-n>` (down, keeping the column); `-` and `<C-p>` go up.
		- ## What LazyVim maps
			- LazyVim maps `j`, `<Down>`, `k` and `<Up>` in Normal and Visual mode to an expression, `v:count == 0 ? 'gj' : 'j'` ([keymaps.lua:8-11](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/config/keymaps.lua#L8-L11), at the installed `855de226`). With no count it becomes `gj`, a display-line move ([[vim/Keyshort/Move by Display Line]]); with a count it stays `j`.
			- It doesn't map `j` in Operator-pending mode, so `dj` and `yj` still take two whole lines.
			- `:verbose nmap` in a headless Neovim 0.13.0 with codekiln's config, on a Markdown page of this garden, found those four maps and nothing from lsg or any other plugin on `+`, `-`, `_`, `<CR>`, `<C-n>` or `<C-p>`. `<C-j>` is taken: LazyVim maps it to "Go to Lower Window".
		- ## Keys that move by logical line
			- [[Answer/Official]] from Neovim's own help, `:help up-down-motions` (`$VIMRUNTIME/doc/motion.txt`):
			- | Key                      | Direction      | Where the cursor lands | `:help`  |
			  | ------------------------ | -------------- | ---------------------- | -------- |
			  | `{count}j`, such as `1j` | down           | same column            | `j`      |
			  | `<C-n>`                  | down           | same column            | `CTRL-N` |
			  | `+` or `<CR>`            | down           | first non-blank        | `+`      |
			  | `{count}k`, such as `1k` | up             | same column            | `k`      |
			  | `<C-p>`                  | up             | same column            | `CTRL-P` |
			  | `-`                      | up             | first non-blank        | `-`      |
			  | `_`                      | count − 1 down | first non-blank        | `_`      |
			- The help lists `j`, `<Down>`, `CTRL-J`, `<NL>` and `CTRL-N` as one motion, "[count] lines downward |linewise|", and says `gj` "differs from 'j' when lines wrap". LazyVim remaps only `j` and `<Down>` of that list, and `CTRL-J` to window movement, which leaves `<C-n>` as the plain `j`.
			- A count on `j` lines up with the gutter: `relativenumber` counts logical lines, so the number beside a line is the count to type.
		- ## Seeing the difference in a Logseq page
			- In an lsg page each block is one buffer line, and `wrap` is on, so a long block takes several screen rows. A bare `j` walks those rows one at a time; `<C-n>` or `1j` jumps to the next block, and `+` lands on that block's `-` bullet.
			- Property lines such as `card-last-interval::` are lines of their own, so `<C-n>` stops on each of them.
		- ## Making plain `j` logical
			- To make a bare `j` logical, delete LazyVim's maps in `~/.config/nvim/lua/config/keymaps.lua`, which LazyVim loads after its own:
			  ~~~lua
			  for _, lhs in ipairs({ "j", "k", "<Down>", "<Up>" }) do
			    vim.keymap.del({ "n", "x" }, lhs)
			  end
			  ~~~
			- On wrapped prose, `gj` and `gk` would then walk the screen rows. Keeping LazyVim's maps and using `<C-n>`, `+` or a count is the smaller change.
