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
		- When the pane narrows, Claude Code does more: it prints the whole conversation again at the new width, below what tmux already holds. A pane squeezed to about 18 columns for a moment leaves a full copy of the conversation in history, one or two words a line, that no later widening repairs. The copy printed before the squeeze widens back, because tmux wrapped that one itself.
		- No tmux, Ghostty or Claude Code setting changes this. Claude Code has no setting that leaves wrapping to the terminal, and [Add a flag that tells Claude Code to emit long lines … and let the terminal emulator handle word wrapping · Issue #43113 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/43113) asks for one; it was open on 2026-12-15.
	- ## How it was checked
		- In a private tmux server (`tmux -L <name> -f /dev/null`) with a 30-column window, a shell printed one long line and Claude Code printed a paragraph. `tmux capture-pane -p -J -S -` joined the shell's line back into one line and left Claude Code's paragraph as separate short lines. `-J` joins only lines the terminal wrapped.
		- After Claude Code printed 120 numbered sentences at 30 columns, the window was widened to 120 columns. Copy mode showed sentences 1 to 90 still broken at 30 columns, followed by the last screenful redrawn at 120.
		- `tmux pipe-pane` logged what Claude Code wrote on the resize: it cleared and redrew the 40 rows of the screen and nothing else. `Ctrl+L` wrote the same kind of screen-only redraw.
	- ## Seen again on 2026-12-21
		- Claude Code 2.1.352, tmux 3.8a, window `gardens:0` with Claude in pane `%251` on the left and LazyVim in `%254` on the right. At 8:00 PM the panes were 96 and 90 columns wide; at 8:48 PM, unzoomed, 66 and 120.
		- Pane `%251` held 42,328 lines of history. About 40,000 of them are 10 to 17 characters long. Measured with `tmux capture-pane -p -S - -E -` and the turn-end times (`done 8:22 PM`) found in the joined text:
		- | History lines | Width        | What it holds                                       |
		  | ------------- | ------------ | --------------------------------------------------- |
		  | 1–1557        | up to 96     | the replies of 7:47–8:22 PM, printed once           |
		  | 1557–11969    | about 17     | a reprint of the replies from about 8:07 to 8:22 PM |
		  | 11969–12242   | 66           | the 8:34 PM reply                                   |
		  | 12242–27201   | about 17     | a second reprint, from about 8:09 to 8:34 PM        |
		  | 27201–27343   | 66           | the 8:38–8:42 PM replies                            |
		  | 27343–42234   | about 17     | a third reprint, from about 8:13 to 8:42 PM         |
		  | 42234–42328   | 187 (zoomed) | the 8:44–8:49 PM replies                            |
		- So the pane was squeezed to about 18 columns three times between 8:22 and 8:44 PM, and returned to 66 each time. Each squeeze added 10,000 to 15,000 narrow lines.
		- What squeezed it is not settled. No agent's transcript from 7:30 to 8:50 PM ran a tmux command that split, resized or re-laid out `gardens:0`; the two `tuicr:review-tmux` splits in that hour went into `logseq-gardener:0`. In a test window, tmux took columns from both panes in turn as the window shrank: at 93 columns, half of 187, the 66-column left pane fell to 18 and the 120-column right pane to 74. The 18 matches. A Ghostty window tiled to half the screen beside another window would do this, but nothing recorded whether it happened.
		- How it was checked: in a private tmux server, Claude Code (`--settings '{"tui":"default"}'`) wrote 12 numbered sentences at 66 columns. `tmux resize-window -x 18` raised the history from 23 lines to 279, and `tmux pipe-pane` showed one full reprint of the conversation, each line ended with `\r\n` and indented with `ESC[6G`. Widening back to 66 printed no second reprint; the 18-column copy stayed in history, and `capture-pane -J` didn't join it. `Ctrl+O` (transcript view) and `Ctrl+L` changed nothing in history.
	- ## Reading earlier output at the current width
		- Set the Claude pane's width before the work starts, and keep it. Splitting the pane later narrows everything printed afterwards.
		- `/exit`, then `claude --resume <name>` in the same pane. On resume Claude Code prints the conversation again at the pane's current width.
		- After a squeeze, `tmux clear-history -t <pane>` drops the narrow copies along with the rest of tmux's history for that pane; the resume above prints the conversation back at the current width.
		- The session transcript on disk, `~/.claude/projects/<path-slug>/<session-id>.jsonl`, has the full text with no line breaks added.
	- ## How the full-screen renderer compares
		- Claude Code's full-screen renderer (`/tui fullscreen`) draws on the terminal's alternate screen and keeps the conversation in its own buffer. Scrolling inside Claude Code, with the mouse wheel or Page Up, shows that buffer laid out at the pane's current width, so the narrow columns don't appear there.
		- Its cost is tmux copy mode: the alternate screen has no scrollback, so copy mode can't scroll back through the conversation. [[Claude/Code/Q/Why can't I scroll up in tmux copy mode when Claude Code is in TUI mode?]] covers that, and it is the reason the classic renderer is the setting here.
		- Claude Code's [full-screen docs](https://code.claude.com/docs/en/fullscreen.md) describe pressing `Ctrl+O` and then `[` in that renderer to write the whole conversation into the terminal's scrollback. Untested here.
