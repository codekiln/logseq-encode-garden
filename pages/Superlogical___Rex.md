logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Superlogical]]
date-created:: [[2026/10]]

- # [Rex](https://www.superlogical.com/rex)
	- A terminal multiplexer whose sessions live on a server, so closing the app, switching devices and reconnecting picks up where the work left off.
	- Sessions open through the web and native macOS and iOS apps, and sharing a live session with other people is built in.
	- Fixes common multiplexer papercuts by making scrollback, selection and scrolling work natively. Compare [[tmux]].
	- Renders terminals with libghostty, the library extracted from [[Ghostty]].
	- Supports OSC 7501, the program-status escape sequence [[Person/Mitchell Hashimoto]] published on 2026-10-06 in [A Terminal Protocol for Program Status (OSC 7501)](https://mitchellh.com/writing/program-status-osc7501). Programs use it to report whether they are idle, working, waiting, finished or failed.
	- ## Status
		- Named Rex and opened for public testing on macOS on 2026-10-05, with invites sent in waves from a waitlist.
		- Shown as in beta with a waitlist on [[2026-12-02 Wed]]. No public source repository yet.
