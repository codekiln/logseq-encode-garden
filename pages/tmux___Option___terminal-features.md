logseq-entity:: [[Logseq/Entity/Software/Option]]
see-also:: [[tmux/Option/terminal-overrides]]

- ### [`terminal-features`](https://man.openbsd.org/tmux#terminal-features)
	- A [[tmux]] server option that adds features tmux may use with an outside terminal. Each entry is a `TERM` pattern followed by feature names such as `RGB` or `hyperlinks`.
	- tmux also turns features on by itself when a terminal answers its version query. tmux 3.8 does this for iTerm2, foot, [[WezTerm]], [[Ghostty]] and Rio, and includes `hyperlinks` for each ([`tty_default_features` at tmux 3.8](https://github.com/tmux/tmux/blob/7f2a35ad3321f9ba57a1062ca73b1f3ff26aca53/tty-features.c#L570)). The stock entry for `xterm*` leaves `hyperlinks` off.
	- Without `hyperlinks`, tmux drops an OSC 8 link's target when it draws the pane and shows only the link's text.
	- ## [[My Notes]]
		- Measured [[2026/12/04]] on tmux 3.8: a client with `TERM=xterm-256color` that answered no version query got no `hyperlinks` feature and no link target in its output. Adding `xterm-256color:hyperlinks` gave it both. See [[tmux/Q/How can I click a link that Claude Code prints inside tmux with mouse mode on and have it open?]].
	- ## Usage
		- Send OSC 8 links to terminals that report `xterm-256color`, such as Windows Terminal and the VS Code terminal:
			- ~~~sh
			  set -as terminal-features ",xterm-256color:hyperlinks"
			  ~~~
		- See what each attached client has:
			- ~~~sh
			  tmux list-clients -F '#{client_termname} #{client_termfeatures}'
			  ~~~
