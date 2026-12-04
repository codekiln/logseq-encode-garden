logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Ghostty/Q/How can I click on links in Ghostty and have them load in the default browser?]], [[tmux/Option/terminal-features]]

- # How can I click a link that [[Claude/Code]] prints inside [[tmux]] with mouse mode on and have it open?
- ## [[AI Answer]]
	- **Short answer:** in [[Ghostty]], ⌘⇧-click. In [[WezTerm]] with the dotfiles' config, ⌘-click on macOS and Ctrl-click on Windows. A ⌘-click alone in Ghostty goes to tmux and opens nothing.
	- **Tested** on [[2026/12/04]] in Ghostty 1.3.1 with tmux 3.8 and `mouse on`: ⌘⇧-click opened an OSC 8 link whose text differed from its URL, a plain `https://` URL, and an absolute file path. A plain click and a ⌘-click opened nothing. The WezTerm click is not tested yet.
	- **What Claude Code prints:** Claude Code 2.1.330 wraps `http` and `https` URLs, including Markdown links shown as their text, in OSC 8 hyperlinks. Inside tmux it does this when `TERM_PROGRAM=tmux` and `TERM_PROGRAM_VERSION` is 3.4 or newer, which tmux sets in each pane.
	- **Why ⌘-click alone fails in Ghostty:** with `mouse on`, tmux asks the terminal for mouse events. Ghostty then checks for a link under the mouse only while Shift is held, and removes the Shift before it compares modifiers, so ⌘⇧-click is read as a ⌘-click on the link ([`Surface.zig` L4714 at v1.3.1](https://github.com/ghostty-org/ghostty/blob/22efb0be2bbea73e5339f5426fa3b20edabcaa11/src/Surface.zig#L4714), [`mouseModsWithCapture` L4479](https://github.com/ghostty-org/ghostty/blob/22efb0be2bbea73e5339f5426fa3b20edabcaa11/src/Surface.zig#L4479)). No Ghostty setting changes this, on v1.3.1 or on `main`: `mouse-shift-capture` covers only Shift, and `mouse-reporting = false` turns tmux mouse mode off. tmux cannot help either, because Ghostty's mouse reports carry no ⌘.
	- **How WezTerm differs:** while the program reports the mouse, WezTerm runs only mouse bindings marked `mouse_reporting = true`, unless Shift is held ([`mouseevent.rs` L924-L930 at 20240203-110809-5046fc22](https://github.com/wezterm/wezterm/blob/20240203-110809-5046fc22/wezterm-gui/src/termwindow/mouseevent.rs#L924-L930)). [codekiln/dotfiles#276 open Claude Code's links on a click inside tmux](https://github.com/codekiln/dotfiles/pull/276) adds those copies of the link bindings, so the usual link click works inside tmux. It also binds the press and the drag, so tmux's stock Ctrl-drag in a pane (`C-MouseDrag1Pane`, `new-pane -M`) no longer reaches tmux from WezTerm on Windows.
	- **When tmux strips the link:** tmux passes OSC 8 on only to a terminal with its `hyperlinks` feature; see [[tmux/Option/terminal-features]]. Ghostty and WezTerm get it from their version reply. Windows Terminal, the VS Code terminal, and WezTerm on Windows if its reply does not reach tmux in WSL, report `xterm-256color` and need `set -as terminal-features ",xterm-256color:hyperlinks"`, which the same pull request adds. Without it, tmux shows only the link text.
	- **Check it yourself:**
		- ~~~sh
		  printf '\e]8;;https://example.com\e\\example\e]8;;\e\\\n'
		  tmux list-clients -F '#{client_termname} #{client_termfeatures}'
		  ~~~
