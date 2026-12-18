logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[tmux/Keyshort/Pane/Resize Pane]], [[tmux/Keyshort/Pane/Zoom Pane]]

- # How can I increase the height of the current [[tmux/Pane]] when there's a split?
	- Asked 2026-12-17. In my words: "how can i increate the size of the current pane in terms of height when there's a split in tmux?"
	- ## [[AI Answer]]
		- Written by Claude Opus 5.5 (`claude-opus-5-5`) in [[Claude Code]], 2026-12-17, against tmux 3.8a and the key bindings `tmux list-keys` shows on this machine.
		- **Short answer:** press `<prefix> Alt-Up` or `<prefix> Alt-Down`, whichever arrow points away from the pane, and keep tapping the arrow; each press moves the border 5 lines. For an exact height, type `<prefix> :` then `resize-pane -y 70%`.
		- ## Which arrow grows the pane
			- The arrow moves the border between the two panes in that direction, so the one to press depends on where your pane sits:
				- In the **bottom** pane, `<prefix> Alt-Up` pushes the border up and the pane grows.
				- In the **top** pane, `<prefix> Alt-Down` pushes the border down and the pane grows.
			- I checked both on a throwaway tmux 3.8a server with a 40-line split: from 20 and 20 lines, `resize-pane -U 5` in the bottom pane gave 15 and 25, and `resize-pane -D 5` in the top pane gave the top pane its 5 lines back.
		- ## The keys
			- These are tmux's stock bindings; the dotfiles' `tmux.conf` doesn't touch them. They're bound with `-r`, so after one prefix you can press the arrow again and again within `repeat-time`, 500 ms by default, without the prefix.
			- `<prefix> Alt-Up` / `<prefix> Alt-Down` run `resize-pane -U 5` / `resize-pane -D 5`.
			- `<prefix> Ctrl-Up` / `<prefix> Ctrl-Down` do the same one line at a time.
		- ## Other ways
			- **An exact height:** `resize-pane -y 70%` at the `<prefix> :` prompt, or `-y 30` for 30 lines. It works from either pane, with no arrow to pick. On the same test server it took the bottom pane from 20 lines to 28 of 40; the border between the panes takes the remaining line.
			- **The mouse:** with mouse mode on, as in the dotfiles, drag the border between the panes.
			- **For a moment:** `<prefix> z` zooms the pane to fill the window and `<prefix> z` again puts the split back, per [[tmux/Keyshort/Pane/Zoom Pane]].
		- ## Sources
			- [tmux(1)](https://man.openbsd.org/tmux.1): `resize-pane` and its `-U`, `-D` and `-y` flags; `bind-key -r` and the `repeat-time` option.
