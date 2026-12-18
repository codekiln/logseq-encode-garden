see-also:: [[My/AI/Rule/Edit-in-Place-When-We-Edit-a-Page-Together]], [[My/AI/Rule/End-what-you-draft-for-me-with-my-AI-disclosure]], [[My/AI/Rule/Draft-Lists-Use-Markdown-Markers]], [[My/AI/Rule/Hand-Me-One-Command-to-Run]], [[My/AI/Rule/Tmux/Window/Max-One-Neovim]]

- When an agent drafts something I will send to other people, such as a chat message, an email, a ticket comment or a reply to someone who reported a problem, it writes the draft in a Markdown file we can both edit. The draft never lives only in the chat reply. This holds in every harness: [[Claude Code]], [[Codex/CLI]], [[GitHub/CoPilot/CLI]] and the rest.
- [[My Note]] [[2026-12-18 Fri]]
	- If ever any of my agentic harnesses want to draft something for me to send to other people, I expect them to not draft it in chat. I expect them to draft it in an area where we can collaboratively edit it in Markdown. And usually, if we're in tmux, that's going to be in the associated neovim, lazyvim session.
- # Why
	- A draft in chat is read-only to me. To change a word I have to copy it out of the pane, fix the lines the pane wrapped, and edit it somewhere else, and the agent never sees my edit. In a file, I change it in place and the agent reads what I changed.
- # How
	- Write the draft to a Markdown file in the repository or garden the work belongs to. Use a scratch file only when the work has no repository.
	- Each link in the draft is a Markdown link, `[text](url)`, so `gx` opens it in LazyVim and the destination renders it. Link a garden page by its GitHub URL pinned to a commit; a wikilink means nothing to the reader in chat or email.
	- In tmux, open the file with `mise run tmux:show-page <file>` from my dotfiles. It opens the file in the LazyVim pane in your window, and starts that pane when the window has none. Then say one line in chat: what the draft is for, where it will be sent, and that it's open to the right.
	- Outside tmux, or when the file couldn't be opened, give me the file's path as a link and say why it isn't open. Leave the draft's text out of the chat reply even then; a copy in chat is the one I'd end up editing.
	- While we revise it together, edit the file in place, per [[My/AI/Rule/Edit-in-Place-When-We-Edit-a-Page-Together]].
	- When you ask whether to post or send it, point the question at the file, so I approve the text I can see and edit. When I say the draft is ready, put it where it will be sent, such as a chat draft in the right thread, if a tool can write one there. The `draft-message-for-codekiln` skill in my dotfiles covers what the message says.
- # Quoting and register
	- When I ask a draft to "quote" the person a reply answers, put their message in a block quote and write the reply under it. The quote sets the context, so the reply doesn't repeat or paraphrase it. Weaving their words into the reply, such as `You suggested "a second token" because "…"`, reads as if I'm quoting them to catch a mistake.
	- Write to the reader as a peer in their own field. A draft that explained package dependencies to a DevOps engineer through an `apt-get` analogy read as if I were trying to make them mad. Being explicit means naming the exact file, line or copy of a token, per [[My/Pref/Writing/Be specific and explicit]]; it never means teaching the reader basics.
- # How it's checked
	- There is no mechanical check yet. A hook sees the agent's reply, and nothing in the reply marks text as meant for someone else, so a hook can't tell a draft from an explanation.
	- The repeatable check is a scripted scenario: ask an agent in each harness, with my global rules loaded, to draft a reply to a colleague's message. It passes when the agent writes a Markdown file and its chat reply names the file without repeating the draft. When I ask for the colleague to be quoted, the draft also holds their message in a block quote with the reply under it, no inline quotes of their words, and no explanation of their own field.
