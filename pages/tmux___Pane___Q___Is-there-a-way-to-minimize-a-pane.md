logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[tmux/Keyshort/Pane/Zoom Pane]], [[tmux/Q/What does it mean to zoom a tmux pane, and how do you zoom out?]], [[nvim/Explanation/When to Use a Terminal in nvim and When to Use a tmux Pane]], [[tmux/Pane/Q/How-can-a-new-split-start-in-the-working-directory-of-the-pane-I-split]]

- # Is there a way to minimize a [[tmux/Pane]]?
	- Asked 2026-12-10. In my words:
		- "Is there a way to minimize a pane in tmux? I find that the built-in shell for NeoVim, I haven't yet memorized a lot of the keyboard shortcuts on navigating to and from it and pasting to and from it. So I tend to just gravitate towards using tmux here."
	- ## [[AI Answer]]
		- Written by Claude Opus 5.5 (`claude-opus-5-5`) in [[Claude Code]], 2026-12-10, against tmux 3.8 and the dotfiles' `chezmoi/dot_config/tmux/tmux.conf` at [`13c6358`](https://github.com/codekiln/dotfiles/blob/13c6358c51b01a4d98275b6faeaed0fc909548fd/chezmoi/dot_config/tmux/tmux.conf).
		- **Short answer:** tmux has no minimize. Zoom does the same job from the other side: in the [[nvim]] pane, press `<prefix> z`, and the nvim pane fills the window while the shell pane keeps running out of sight. Press `<prefix> z` again to bring the split back. It's a stock key, and your config leaves it alone, so there is nothing to change.
		- ## Getting to the hidden shell and back
			- `<prefix> ;` moves to the pane you were in before, and leaving a zoomed pane unzooms the window, so the shell reappears beside nvim.
			- `<prefix> ;` takes you back to nvim, which stays unzoomed. Press `<prefix> z` to hide the shell again.
			- The window's name in the status line ends in `Z` while it is zoomed, so you can tell a hidden pane is there.
			- I checked on 2026-12-10, on a throwaway tmux 3.8 server, that `last-pane`, the command behind `<prefix> ;`, leaves the window unzoomed.
		- ## Putting the shell away for longer
			- `<prefix> !` moves the shell pane into a window of its own, and nvim gets the whole window back without a zoom.
			- `<prefix> l` switches between the two windows.
			- To make it a split again, go to the nvim window and type `<prefix> :` then `join-pane -s !` and Enter. `!` names the last window you were in. No stock key does this step.
		- ## Sources
			- [tmux(1)](https://man.openbsd.org/tmux.1), DEFAULT KEY BINDINGS: `z` "Toggle zoom state of the current pane", `!` "Break the current pane out of the window", `;` "Move to the previously active pane", `l` "Move to the previously selected window".
