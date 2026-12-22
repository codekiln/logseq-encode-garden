logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[AI/Coding/Idea/26/12/A-tmux-Tree-Ordered-by-Priority]], [[tmux/session/Picker/Q/Is-there-an-easy-way-to-reorder-the-sessions-in-the-session-picker]]

- # What do the numbers to the left of the colons in the [[tmux]] tree view ([[tmux/Prefix]] `s`, [[tmux/Command/choose-tree]]) mean? They don't signify anything to me yet.
	- ## [[AI Answer]]
		- **Short answer:** on a window row, the number before the colon is the window's index, the number you'd type after [[tmux/Prefix]] to jump to it. A session row has no number there: the word before its colon is the session's name. The number in parentheses at the far left of every row is something else, a shortcut key for that row.
		- [[Answer/Official]] from the formats compiled into tmux 3.8a, read with `strings "$(mise which tmux)"`; the [tmux manual, `choose-tree`](https://man.openbsd.org/tmux#choose-tree) says `-F` sets the format of each item and `-K` the format of each shortcut key.
			- A session row is `#{session_name}: #{session_windows} windows (created …)`, plus `(attached)` when a client shows it, as in `dotfiles: 8 windows (attached)`.
			- A window row is `#{window_index}: #{window_name}#{window_raw_flags} (#{window_panes} panes)`, as in `25: reaper-closes-finished-workers (2 panes)`.
			- The shortcut key is `#{line}` for the first ten rows, `(0)` to `(9)`, then `M-a` to `M-z`. It counts rows from the top of the list as it is drawn, so the same window gets a different key when you expand a session above it.
		- **Why the indexes have gaps.** On [[2026-12-22 Tue]], `work` showed windows 0 and 6, and `dotfiles` showed 0, then 20 to 26.
			- `mise run tmux:ai-lazyvim` opens the session's managing agent at index 0 with `--manager`, and every worker at one past the session's highest index (`index=$((last + 1))` in `~/.config/mise/tasks/tmux/ai-lazyvim`).
			- `renumber-windows` is `off` in this tmux, so when a window closes, by hand or through `tmux:reap-workers`, the numbers after it stay put. The manual: "If on, when a window is closed in a session, automatically renumber the other windows in numerical order."
			- So `dotfiles:20` is the oldest worker still open; nineteen windows before it have closed since the session started.
		- **Session order** in this picker comes from the binding `bind s choose-tree -Zs -O index`. For a session, `index` is its internal id (`$0`, `$45`, …), which follows the order the sessions were created; `work` is `$0`, so it is first. tmux has no command that renumbers a session's id.
		- [[AI/Coding/Idea/26/12/A-tmux-Tree-Ordered-by-Priority]] is the idea this question led to: make these numbers mean priority.
