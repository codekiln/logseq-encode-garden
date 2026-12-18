tags:: [[Idea]]
date-created:: [[2026-12-15 Tue]]
see-also:: [[tmux/Q/How can I open a link that Claude Code prints from tmux copy mode with the keyboard?]], [[logseq-url]], [[nvim/Plugin/sidekick.nvim]], [[My/Pref/Dev/AI/Workflow/tmux-AI-LazyVim]]

- # Open agent links in the LazyVim pane
	- A system URL scheme, like `logseq://` or `obsidian://`, whose links open a file in the LazyVim that sits to the right of the AI agent in the same tmux window. Agents would write their file links in that scheme, so following one lands in the editor beside the agent.
	- [[My Note]] [[2026-12-15 Tue]]
		- Given my preference for having AI windows on the left and then LazyVim on the right, could I make a system level URL protocol, kind of like the logseq:// or obsidian:// which makes use of this convention so that AIs could make hyperlinks where if I followed the system link for that, like I think in my dotfiles, if I use copy mode in tmux and I put the cursor over a link and I press capital O, then I end up opening the link in the system viewer. Well, can I teach my AI agents so that they end up making links so that if I open them that way, it actually opens in the exact LazyVim that's on the right side of the pane? That way I'd have my own kind of homebrewed agentic integrated development environment.
	- ## Related
		- [[AI/Coding/Idea/26/12/Let-Agent-Links-Change-What-I-See-in-tmux-and-LazyVim]] — the broader idea this is one case of: one link scheme for AI-driven terminal actions that change focus, run a handler, or lead to a page.
		- [[AI/Coding/Idea/26/12/Follow-a-Markdown-Link-to-a-tmux-Pane-and-a-Neovim-Heading]] — builds on this idea: a link followed from LazyVim focuses a tmux pane, and a buffer and heading in that pane's Neovim.
		- [[tmux/Q/How can I open a link that Claude Code prints from tmux copy mode with the keyboard?]] — `O` in copy mode opens the link under the cursor with the system handler.
		- [[logseq-url]] — the `logseq://` scheme for linking to a page in a graph.
		- [[nvim/Plugin/sidekick.nvim]] and [[LazyVim/Tutorial/Use Claude Code from Neovim with sidekick.nvim]] — the plugin that joins Claude Code and LazyVim.
		- [[My/AI/Rule/How to Communicate Effectively With Me/A pointer carries a link, an id with a slug, and a reason]] — links an agent writes should be ones nvim can follow.
