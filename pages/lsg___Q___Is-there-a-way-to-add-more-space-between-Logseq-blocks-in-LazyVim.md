logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[nvim/Plugin/render-markdown.nvim]], [[nvim/Option/linespace]]

- # Is there any way to make Logseq-flavored Markdown documents rendered with [[lsg]] use more spacing between the Logseq blocks when rendered in [[LazyVim]], using its custom [[Neovim/PLugin]]?
	- ## [[AI Answer]]
		- **Short answer:** neither lsg nor [[nvim/Plugin/render-markdown.nvim]] has a setting for it, and a terminal can't change line height. A few lines of Lua in your Neovim config can draw an empty virtual line above every block, which looks like a gap and never touches the file.
		- ## What each part offers
			- **lsg:** its [[nvim]] plugin draws no Markdown ([lsg/Rendering in Neovim](https://github.com/codekiln/logseq-gardener/blob/main/logseq-gardener-docs/pages/lsg___Rendering%20in%20Neovim.md)). Its display code, [lua/lsg/display.lua](https://github.com/codekiln/logseq-gardener/blob/main/lua/lsg/display.lua) as of v0.0.149, sets folds, inlay hints, code lenses and the highlight colour, and nothing that spaces lines.
			- **render-markdown.nvim:** the bullet options `left_pad` and `right_pad` pad sideways only. The one setting that adds whole lines, `heading.border_virtual`, draws borders above and below headings, not list items (`lua/render-markdown/settings.lua` in the installed copy).
			- **[[nvim]]:** [[nvim/Option/linespace]] adds pixels between lines, but `:h 'linespace'` says "only in the GUI", so it works in [[Neovide]] and does nothing in [[Ghostty]] or [[tmux]]. It also spaces every line, not just the first line of each block.
		- ## The workaround: a virtual line above each block
			- `nvim_buf_set_extmark` with `virt_lines` and `virt_lines_above = true` draws a line that the cursor skips and that is never saved ([:h nvim_buf_set_extmark()](https://neovim.io/doc/user/api.html#nvim_buf_set_extmark())).
			- Put this in `~/.config/nvim/lua/config/autocmds.lua`:
				- ~~~lua
				  -- Draw an empty virtual line above each Logseq block, so blocks sit apart.
				  local ns = vim.api.nvim_create_namespace("logseq_block_gap")
				  local function gap(buf)
				    vim.api.nvim_buf_clear_namespace(buf, ns, 0, -1)
				    for i, line in ipairs(vim.api.nvim_buf_get_lines(buf, 0, -1, false)) do
				      if i > 1 and line:match("^\t*%- ") then
				        vim.api.nvim_buf_set_extmark(buf, ns, i - 1, 0, {
				          virt_lines = { { { "", "" } } },
				          virt_lines_above = true,
				        })
				      end
				    end
				  end
				  vim.api.nvim_create_autocmd({ "BufEnter", "TextChanged", "InsertLeave" }, {
				    pattern = "*.md",
				    callback = function(args)
				      if vim.fs.root(args.buf, "logseq") then
				        gap(args.buf)
				      end
				    end,
				  })
				  ~~~
			- It runs only in a `.md` file inside a folder that holds a `logseq/` folder, so Markdown outside a Logseq graph keeps its normal spacing.
			- The cursor skips the gap, so `j` and `k` still move one block line at a time.
			- To space only top-level blocks, change the pattern to `"^%- "`.
			- Checked in headless Neovim 0.13.0 on `- a`, `\t- b`, a continuation line and `- c`: it placed gaps above `b` and `c` only. Not yet tried in codekiln's own LazyVim.
		- ## Caveats
			- A line inside a fenced code block that starts with `- ` gets a gap too.
			- The gap redraws after you leave insert mode, not on each keystroke.
			- If you want this built into lsg as an option, it would go in `lua/lsg/display.lua` beside `inlay_hints` and `codelens`.
