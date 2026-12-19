alias:: [[Person/MeanderingProgrammer/GitHub/render-markdown.nvim]]
logseq-entity:: [[Logseq/Entity/Software/Plugin]]

- # [render-markdown.nvim](https://github.com/MeanderingProgrammer/render-markdown.nvim)
	- An [[nvim]] plugin that renders [[Markdown]] decorations inline using Neovim's virtual-text UI — headings, callouts, tables, and code blocks — with no external CLI and no separate terminal pane.
	- ## Key features
		- In-buffer rendering via Neovim's virtual-text API; no [[glow]] or other process required
		- Auto-updates as you type
		- Renders headings, callouts, tables, checkboxes, and code block backgrounds
	- ## In my dotfiles
		- Loaded from my fork, [codekiln/render-markdown.nvim](https://github.com/codekiln/render-markdown.nvim), branch `fix/table-border-tab-indent`, until upstream draws the borders of a tab-indented table over its rows. [[My/Dotfiles/Q/How-much-of-my-Neovim-plugin-stack-should-I-own]] weighs the fork against the other options.
		- A wide table's wrapped rows turn raw under the cursor, so the page cannot be scrolled through a tall table one screen row at a time. [[LazyVim/Q/How-do-I-scroll-a-Markdown-table-by-screen-line]] weighs the options; `<leader>ct` opens the table in a float that scrolls by row.
