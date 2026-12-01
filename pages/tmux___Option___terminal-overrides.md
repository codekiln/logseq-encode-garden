logseq-entity:: [[Logseq/Entity/Software/Option]]
see-also:: [[tmux/Option/theme]], [[WezTerm]], [[Ghostty]]

- ### [`terminal-overrides`](https://man.openbsd.org/tmux#terminal-overrides)
	- A [[tmux]] server option that changes the terminfo capabilities tmux uses for an outside terminal. Each entry is a `TERM` pattern followed by capabilities; `name@` removes a capability.
	- It is the way to remove a feature tmux turned on, because `terminal-features` can only add features. tmux applies the entries when a client attaches, so a client already attached keeps its old capabilities until it reattaches.
	- `client_termfeatures` keeps listing a feature after its capabilities are removed, so check the result by testing the behaviour, not that list.
	- ## [[My Notes]]
		- Measured [[2026/12/01]] on tmux 3.8: tmux turned on `margins` for [[WezTerm]] 20240203-110809-5046fc22 from its version reply. WezTerm then cut off lines in the left pane of a side-by-side layout. Removing the margin capabilities fixed it; [[Ghostty]], which connects as `xterm-ghostty`, was not affected.
	- ## Usage
		- Remove left and right margins (`Enmg`, `Dsmg`, `Clmg`, `Cmg`) for clients that report `xterm-256color`:
			- ~~~sh
			  set -as terminal-overrides ",xterm-256color:Enmg@:Dsmg@:Clmg@:Cmg@"
			  ~~~
		- Read the current entries and what each attached client reports:
			- ~~~sh
			  tmux show -s terminal-overrides
			  tmux list-clients -F '#{client_termname} #{client_termtype} #{client_termfeatures}'
			  ~~~
