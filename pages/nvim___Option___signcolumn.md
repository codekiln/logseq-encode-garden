logseq-entity:: [[Logseq/Entity/Software/Option]]

- ### [`'signcolumn'`](https://neovim.io/doc/user/options.html#'signcolumn')
	- An [[nvim]] option that says when to draw the sign column, the strip left of the line numbers where plugins put marks such as Git changes and diagnostics. Its short name is `'scl'`, it is local to a window, and its default is `"auto"`, drawn only when a line has a sign.
	- Other values: `"yes"` always, `"no"` never, `"auto:N"` or `"yes:N"` for up to N signs side by side, and `"number"` to draw signs over the line numbers.
	- [[LazyVim]] sets `signcolumn = "yes"` so text doesn't shift sideways when the first sign appears ([LazyVim v16.0.3 `options.lua` line 97](https://github.com/LazyVim/LazyVim/blob/v16.0.3/lua/lazyvim/config/options.lua#L97)).
	- LazyVim also sets `'statuscolumn'`, which redraws the whole left strip, signs, line numbers and folds, through [[nvim/Plugin/snacks.nvim]]. snacks puts Git signs on the right of that strip and other signs on the left ([LazyVim v16.0.3 `options.lua` line 105](https://github.com/LazyVim/LazyVim/blob/v16.0.3/lua/lazyvim/config/options.lua#L105)).
	- `:verbose set signcolumn?` names the file that last set it. To see which plugin placed a sign, list the buffer's sign extmarks, as [[LazyVim/Q/What-are-the-blue-and-green-bars-and-red-marks-beside-the-line-numbers]] shows.
