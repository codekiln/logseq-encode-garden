logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[nvim/Plugin/render-markdown.nvim]]

- # How do I scroll a [[Markdown]] table by screen line in [[LazyVim]]?
	- Asked [[2026-12-19 Sat]], reading the "Signals, and what each becomes" table on [[My/AI/Continual-Learning-Policy]] in a split pane about 95 columns wide: "I can't seem to scroll by a small enough unit to make tables useful … it kind of jumps around and I can't actually see a continuous set of things." [codekiln/dotfiles#751 · Scroll Markdown tables by screen line in LazyVim](https://github.com/codekiln/dotfiles/issues/751) holds the request.
	- ## [[AI Answer]]
		- **Short answer:** press `<leader>ct` with the cursor on the table. It opens the table in a float drawn as plain lines, so `j`, `k`, `<C-e>` and the mouse wheel move one screen row at a time, and `q` closes it. The key arrived with [codekiln/dotfiles#755 · View a Markdown table by screen row with `<leader>ct`](https://github.com/codekiln/dotfiles/pull/755). For a table whose columns are short, `<leader>uw` turns soft wrap off and puts each row on one screen line.
		- Every screen below was captured on 2026-12-19 from the deployed LazyVim in a 95-column tmux pane: Neovim 0.13.0, LazyVim at `855de226`, and render-markdown.nvim from codekiln's fork at `14d48b93`, which is upstream 8.15.0 plus the tab-indent border fix.
		- ## Why the table jumps
			- render-markdown.nvim wraps the cells of a row that is wider than the window, because `pipe_table.wrap` is on by default ([settings.lua:1704](https://github.com/codekiln/render-markdown.nvim/blob/14d48b934b53eee46278a95569ed4db1e22ebfe8/lua/render-markdown/settings.lua#L1704)). It hides the row's buffer line ([marks.lua:87](https://github.com/codekiln/render-markdown.nvim/blob/14d48b934b53eee46278a95569ed4db1e22ebfe8/lua/render-markdown/lib/marks.lua#L87)) and draws the wrapped row as virtual lines above the next line it shows ([replacements.lua:49](https://github.com/codekiln/render-markdown.nvim/blob/14d48b934b53eee46278a95569ed4db1e22ebfe8/lua/render-markdown/lib/replacements.lua#L49)). In the example every body row wraps, so the whole table body hangs above the bullet that follows it, and no table row has a line number.
			- When the cursor lands on a hidden row, the plugin draws that row as raw Markdown. The check comes before the `anti_conceal` settings are read, so no setting changes it ([ui.lua:209-215](https://github.com/codekiln/render-markdown.nvim/blob/14d48b934b53eee46278a95569ed4db1e22ebfe8/lua/render-markdown/core/ui.lua#L209-L215)). A row drawn on up to eleven screen rows becomes three or four raw ones, and the rows below it shift up.
			- LazyVim maps `j` to `gj` ([keymaps.lua:8](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/config/keymaps.lua#L8)), turns `smoothscroll` on and keeps the cursor `scrolloff = 4` lines from the edge ([options.lua:90-100](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/config/options.lua#L90-L100)). Those already scroll by screen line; the table's redraw under the cursor is what jumps.
		- ## The options, on the example table
			- ### `j` and `k` in the page
				- Each press puts the cursor on the next row, which turns raw while the rows around it stay rendered:
				  ~~~text
				      2   │ │ │ ├──────────────────────────┼──────────────────────────┼─────────────────────────┤
				                │ An incident              │ An incident page         │ A test that fails on    │
				                │                          │                          │ the incident's state,   │
				     25   │ │ │ | codekiln corrects an agent in chat | The session transcript | An eval case
				          built from the smallest invented example that reproduces the fault, per [[My/AI/Rule/
				          Suggest-Fixes-That-Reach-Every-Agent]]. codekiln's words go on the rule page only when
				          they say something no page says yet |
				                │ codekiln edits or        │ Git history: agents'     │ A before and after      │
				  ~~~
			- ### `<C-e>`, `<C-y>` and the mouse wheel in the page
				- These scroll one screen row while the cursor stays outside the table. The example table is taller than the pane, and Neovim keeps the cursor on screen, so scrolling drags the cursor onto a hidden row and that row turns raw.
				- Pressing `<C-e>` from the heading, the top of the pane showed "A review comment by codekiln", then "codekiln corrects an agent in chat", which comes earlier in the table, then "codekiln edits or reverts an agent's work", then "A review comment by codekiln" a second time. This is the jumping in the issue.
				- `:set scrolloff=0` keeps the cursor on the top line instead, so the top row is always the raw one.
				- A table shorter than the pane scrolls cleanly when the cursor starts below it.
			- ### render-markdown's table settings
				- No setting keeps the cursor's row rendered, for the reason in `ui.lua` above.
				- `pipe_table = { wrap = false }` keeps each row on its buffer line, padded to the widest cell. Soft wrap then breaks it across the pane, and the borders no longer line up:
				  ~~~text
				      1   │ │ │ │ An incident                               │ An incident page
				                                                                  │ A test that fails on the
				          incident's state, plus an eval case when the fault was an agent's judgment
				  ~~~
			- ### Soft wrap off, `<leader>uw`
				- LazyVim's "Toggle Wrap" ([keymaps.lua:148](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/config/keymaps.lua#L148)) puts each row on one screen line, and render-markdown stops wrapping cells. `j` and `<C-e>` then go one row at a time, but text past the pane's right edge needs `zl` or `zL`:
				  ~~~text
				  󰫎   4   │ ○  󰲣 Signals, and what each becomes
				                ┌───────────────────────────────────────────┬────────────────────────────────────
				      3   │ │ ◆ │ Signal                                    │ Where it is already recorded
				      2   │ │ │ ├───────────────────────────────────────────┼────────────────────────────────────
				      1   │ │ │ │ An incident                               │ An incident page
				     25   │ │ │ | codekiln corrects an agent in chat | The session transcript | An eval case buil
				      1   │ │ │ │ codekiln edits or reverts an agent's work │ Git history: agents' commits carry
				  ~~~
				- Good for scanning the left columns; the third column of the example is off screen.
			- ### A pipe-table viewer
				- [[glow]] wraps the cells, but cut the second header short, as "Where it is already rec…". pandoc's plain writer laid the columns out from the delimiter row's dashes, which a Logseq table writes as three per column, and left the third column past the pane. markdown-preview.nvim's `<leader>cp`, from LazyVim's markdown extra, renders the page in a browser, outside the terminal.
				- `<leader>ct` is a viewer inside LazyVim. It reads the table with treesitter and draws it in a float the width of the window, with each cell wrapped, a border between rows and the cursor on the row it was on. Links show their text, and code loses its backticks:
				  ~~~text
				  ╭────────────────────────────────────── Table: q closes ──────────────────────────────────────╮
				  │┌───────────────────┬─────────────────────────┬─────────────────────────────────────────────┐│
				  ││ Signal            │ Where it is already     │ What the agent that sees it writes          ││
				  ││                   │ recorded                │                                             ││
				  │├───────────────────┼─────────────────────────┼─────────────────────────────────────────────┤│
				  ││ An incident       │ An incident page        │ A test that fails on the incident's state,  ││
				  ││                   │                         │ plus an eval case when the fault was an     ││
				  ││                   │                         │ agent's judgment                            ││
				  │├───────────────────┼─────────────────────────┼─────────────────────────────────────────────┤│
				  ││ codekiln corrects │ The session transcript  │ An eval case built from the smallest        ││
				  ││ an agent in chat  │                         │ invented example that reproduces the fault, ││
				  ~~~
				- Each `<C-e>` in the float scrolls one of these lines. The float shows plain text, without link icons or code highlighting, and does not update if the page changes while it is open.
			- ### Logseq blocks in place of a table
				- A row written as a block, with one child block per column, is ordinary text: every scroll key goes one screen line, in Neovim and in Logseq alike.
				  ~~~text
				  - An incident
				  	- Recorded in: an incident page
				  	- The agent writes: a test that fails on the incident's state, plus an eval case when the fault was an agent's judgment
				  ~~~
				- The columns are no longer side by side, so comparing one column down the rows takes longer.
		- ## Recommendation
			- Read a wide table with `<leader>ct`. It keeps the page as it is, works in any pane width, and scrolls one row at a time with the keys you already use.
			- Use `<leader>uw` to scan a table whose columns are short enough to fit the pane.
			- When a table's cells hold sentences, as the example's third column does, blocks read better than a table in every editor, and the choice is the writer's when the page is written.
	- ## In the dotfiles
		- `<leader>ct` is `chezmoi/dot_config/nvim/lua/config/markdown_table_view.lua`, mapped in `lua/config/keymaps.lua`. `test/nvim-markdown-table-view.sh` checks it on a table in a tab-indented block before each commit that touches it, and the OpenSpec change `view-markdown-table-by-line` records the options weighed. [codekiln/dotfiles#755 · View a Markdown table by screen row with `<leader>ct`](https://github.com/codekiln/dotfiles/pull/755) made the change.
