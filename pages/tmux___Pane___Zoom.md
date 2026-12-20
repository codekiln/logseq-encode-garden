see-also:: [[nvim/Plugin/snacks.nvim/Zen/Zoom]]

- # tmux pane zoom
	- Zooming a [[tmux/Pane]] makes it fill its whole [[tmux/Window]]; the window's other panes stay in the layout but aren't drawn until the pane is unzoomed. `man tmux` describes `resize-pane -Z` as "the active pane is toggled between zoomed (occupying the whole of the window) and unzoomed (its normal position in the layout)."
	- The default key is [[tmux/Prefix]] `z` ([[tmux/Keyshort/Pane/Zoom Pane]]); pressing it again unzooms. `#{pane_zoomed}` is `1` while the active pane is zoomed.
	- More on what it looks like and how to check it: [[tmux/Q/What does it mean to zoom a tmux pane, and how do you zoom out?]].
	- [[nvim/Plugin/snacks.nvim/Zen/Zoom]] is the same idea one level down, for one Neovim window inside the pane.
