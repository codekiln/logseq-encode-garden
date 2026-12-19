tags:: [[Idea]]
date-created:: [[2026-12-18 Fri]]
see-also:: [[AI/Coding/Idea/26/12/Open-Agent-Links-in-the-LazyVim-Pane]], [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]]

- # Follow a Markdown link to a tmux pane and a Neovim heading
	- Agents write Markdown links in my knowledge gardens whose address uses a custom scheme, the way `obsidian://` and `logseq://` links do. In LazyVim, a keyboard shortcut on such a link focuses the [[tmux]] pane it names. One step further, the link names a buffer and a heading too, and the shortcut opens that buffer at that heading in the Neovim running in that pane.
	- Builds on [[AI/Coding/Idea/26/12/Open-Agent-Links-in-the-LazyVim-Pane]], which follows an agent's link from tmux copy mode into the LazyVim beside the agent. This one is followed from inside LazyVim, from a page in a garden, and its target is any pane.
	- Feasibility, with a recommendation and the smallest prototype that would prove it: [[AI/Coding/Idea/26/12/Follow-a-Markdown-Link-to-a-tmux-Pane-and-a-Neovim-Heading/Q/How-could-a-Markdown-link-focus-a-tmux-pane-and-a-heading-in-its-Neovim]]. In short, `gx` already passes any Markdown link's target to `vim.ui.open`, so wrapping `vim.ui.open` in my Neovim config can handle a `tmux://` link without registering a scheme with macOS or Linux.
	- Part of [[AI/Coding/Idea/26/12/Let-Agent-Links-Change-What-I-See-in-tmux-and-LazyVim]], the broader idea of one link scheme for AI-driven terminal actions, including a manager's link that takes me to a worker's Decision page.
	- [[My Note]] [[2026-12-18 Fri]]
		- When agents write Markdown in my knowledge gardens, they can write Markdown links. And those Markdown links can be to addresses that have custom file handlers like obsidian:// or logseq:// or something similar to that. I would like it if my agents could put things in my Markdown where if I entered a LazyVim keyboard shortcut, then it would focus a tmux pane. I think, if I'm not mistaken, the idea was to go one step further and also make a protocol that could not only focus a tmux pane, but could focus a given heading in a given buffer of NeoVim in that pane.
