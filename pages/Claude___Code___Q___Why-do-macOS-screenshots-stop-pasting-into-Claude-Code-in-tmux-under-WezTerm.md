logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Claude/Code/Q/How-do-I-configure-my-terminal-so-Claude-Code-can-paste-images-from-the-clipboard-when-it-runs-in-WSL-and-inside-tmux]]

- # Why do macOS screenshots stop pasting into [[Claude/Code]] in [[tmux]] under [[WezTerm]]?
	- Observed 2026-12-10 on macOS 26.7.3, Claude Code 2.1.340 CLI in [[tmux]] 3.8, in [[WezTerm]] 20240203-110809-5046fc22 and [[Ghostty]] 1.4.0.
	- What happened, in order:
		- In WezTerm, attached to tmux, a screenshot from the macOS screenshot tool did not paste into the Claude Code session.
		- I detached WezTerm from tmux, opened Ghostty, attached to the same tmux session and pasted. It still did not paste.
		- With Ghostty attached to the same Claude Code session, I took a new screenshot and pasted. That one pasted.
	- What I want to know: what stops the image from reaching Claude Code? Is it the screenshot never reaching the clipboard, WezTerm or tmux catching the paste key, or Claude Code reading the clipboard from a process that can't see it? And why does a new screenshot work once Ghostty is the attached client?
