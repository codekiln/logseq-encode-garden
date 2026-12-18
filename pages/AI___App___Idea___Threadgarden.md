- # Threadgarden
	- I want to talk to Claude Code and Codex in a Logseq garden. The page is the conversation, not an export I have to remember to make.
	- Someone asks, “What prompt did you use?” I want to send them a link to the exact prompt, not scroll through a tmux pane hoping the first screen is still there. I want to follow that link from another conversation months later, even if I've switched tools or computers.
- ## A fictional session, laid out as a Logseq outline
	- ### Left pane · `AI/2026/12/18/Flashcard-Review`
		- **Me:** What's the smallest way to try reviewing a deck in LazyVim?
		  id:: 456565e0-1055-4d5e-9c2b-0e1bf43d4924
		- **AI response · Claude Code:** Start with a sample deck. Open it, reveal one answer, and grade it without leaving the keyboard.
		  id:: 2aca004b-683d-475a-9a18-5b3db38a72b8
			- Tool activity · 2 events
			  collapsed:: true
				- Read the sample deck.
				- Checked which review commands are available.
		- **Me:** Keep this read-only for the first pass.
	- ### Right split · `AI/2026/12/18/Flashcard-Review/Tasks`
		- TODO Make a sample deck.
		- TODO Try one review from the keyboard.
		- Back to the exact prompt: ((456565e0-1055-4d5e-9c2b-0e1bf43d4924))
	- ### A different session · `AI/2026/12/19/Deck-Handoff`
		- **Me → Codex:** Pick up from this reply: ((2aca004b-683d-475a-9a18-5b3db38a72b8))
		- These are live block references on this page. In the app they would cross pages. A delegated review could live under the first session's `/Agents/Reviewer` namespace and link back to the turn that asked for it.
- ## What I'd keep separate
	- **Editor:** [[LazyVim]] and [[Person/codekiln/GitHub/logseq-gardener]] handle ordinary Logseq files, folds, and links. An opt-in companion plugin adds Send, replies, and approvals. A tool call can fold away; a question waiting for me can't.
	- **Transport:** Try [Agent Client Protocol](https://agentclientprotocol.com/protocol/v1/prompt-turn) with the [Claude adapter](https://github.com/agentclientprotocol/claude-agent-acp) and [Codex adapter](https://github.com/agentclientprotocol/codex-acp). [CodeCompanion](https://github.com/olimorris/codecompanion.nvim) is a Neovim precedent. [Conductor](https://www.conductor.build/docs/reference/harnesses) organizes workspaces around several harnesses; here the unit I want to keep is the conversation.
	- **History:** One dated, searchable page per chat. Save the exact text sent; edits made later shouldn't silently replace it. Store a native session pointer where available, but don't require it to read the chat. Link to screenshots as relative assets; [Snacks.image](https://github.com/folke/snacks.nvim/blob/main/docs/image.md) is worth trying for in-editor previews. [[tmux]] runs the processes and gives me an escape hatch, not a transcript.
	- **Boundaries:** Keep work and home in separate graphs with separate credentials and sync destinations. Commit the conversation I mean to keep, not raw tool output by default. Folding is a display choice, not privacy.
- ## First experiment
	- In a scratch garden, send a block to Claude with an explicit keypress. Keep typing the next prompt while the answer comes in. Let the editor insert the reply and fold a harmless tool call without overwriting that draft.
	- Close tmux, reopen the garden, find the page by title, and jump to the exact first prompt. From a second page, pass a selected excerpt to Codex. The link is for me; only the excerpt I chose should go to the other agent.
	- If that feels better than switching between two CLIs, try the live task split and child sessions next. No need to build a dashboard or import years of history to find out.
