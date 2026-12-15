logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Claude/Code/Q/Why can't I scroll up in tmux copy mode when Claude Code is in TUI mode?]], [[herdr/Explanation/Doubled History After a Pane Resize]]

- # Why does [[Claude/Code]] scrollback stay narrow in [[tmux]] copy mode after the pane widens?
	- Observed with Claude Code 2.1.346 on its classic renderer (`"tui": "default"`), [[tmux]] 3.8 and [[Ghostty]], 2026-12-15.
	- ## The symptom
		- A Claude Code pane is zoomed or widened. Entering copy mode and scrolling up shows earlier replies as a column about 25 characters wide down the left edge, with the rest of the pane empty. Words break mid-word, as in `example-in` / `fra's`. The bottom screenful looks normal.
		- The pane had been narrow while those replies printed. In this case two side-by-side splits, a shell and then LazyVim, had left the Claude pane about a quarter of the window wide.
	- ## [[AI Answer]]
		- [[AI/Response]]
		- Claude Code's classic renderer wraps its text itself, at the pane width in force when it prints. The ends of those lines are real line ends, so tmux stores them as separate lines. tmux reflows only lines the terminal wrapped, so it can't widen these when the pane grows.
		- When the pane widens, Claude Code repaints only the rows on the screen at the new width. The rows already in tmux's history keep the width they were printed at. Scrolling up crosses from the repainted screenful into that older, narrow text.
		- No tmux, Ghostty or Claude Code setting changes this. Claude Code has no setting that leaves wrapping to the terminal, and [Add a flag that tells Claude Code to emit long lines … and let the terminal emulator handle word wrapping · Issue #43113 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/43113) asks for one; it was open on 2026-12-15.
	- ## How it was checked
		- In a private tmux server (`tmux -L <name> -f /dev/null`) with a 30-column window, a shell printed one long line and Claude Code printed a paragraph. `tmux capture-pane -p -J -S -` joined the shell's line back into one line and left Claude Code's paragraph as separate short lines. `-J` joins only lines the terminal wrapped.
		- After Claude Code printed 120 numbered sentences at 30 columns, the window was widened to 120 columns. Copy mode showed sentences 1 to 90 still broken at 30 columns, followed by the last screenful redrawn at 120.
		- `tmux pipe-pane` logged what Claude Code wrote on the resize: it cleared and redrew the 40 rows of the screen and nothing else. `Ctrl+L` wrote the same kind of screen-only redraw.
	- ## Reading earlier output at the current width
		- Set the Claude pane's width before the work starts, and keep it. Splitting the pane later narrows everything printed afterwards.
		- `/exit`, then `claude --resume <name>` in the same pane. On resume Claude Code prints the conversation again at the pane's current width.
		- The session transcript on disk, `~/.claude/projects/<path-slug>/<session-id>.jsonl`, has the full text with no line breaks added.
	- ## How the full-screen renderer compares
		- Claude Code's full-screen renderer (`/tui fullscreen`) draws on the terminal's alternate screen and keeps the conversation in its own buffer. Scrolling inside Claude Code, with the mouse wheel or Page Up, shows that buffer laid out at the pane's current width, so the narrow columns don't appear there.
		- Its cost is tmux copy mode: the alternate screen has no scrollback, so copy mode can't scroll back through the conversation. [[Claude/Code/Q/Why can't I scroll up in tmux copy mode when Claude Code is in TUI mode?]] covers that, and it is the reason the classic renderer is the setting here.
		- Claude Code's [full-screen docs](https://code.claude.com/docs/en/fullscreen.md) describe pressing `Ctrl+O` and then `[` in that renderer to write the whole conversation into the terminal's scrollback. Untested here.
