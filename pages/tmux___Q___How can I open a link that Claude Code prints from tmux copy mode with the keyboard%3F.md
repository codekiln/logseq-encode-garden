logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[tmux/Q/How can I click a link that Claude Code prints inside tmux with mouse mode on and have it open?]], [[tmux/Mode/Copy]], [[Ghostty/Q/How can I click on links in Ghostty and have them load in the default browser?]]

- # How can I open a link that [[Claude/Code]] prints from [[tmux]] copy mode with the keyboard?
- ## [[AI Answer]]
	- **Short answer:** with the dotfiles' config, enter copy mode, put the cursor on the link and press `O`. It opens the selection if there is one, or else the link's target, or else the URL or path in the text under the cursor. A relative path opens from the pane's directory. Stock tmux has no key that opens a link.
	- **Why copy mode can see a Markdown link's target:** tmux 3.4 and newer keep each OSC 8 target in the pane, whether or not the outer terminal shows links, and copy mode reports the one under the cursor as `#{copy_cursor_hyperlink}` ([`window-copy.c` L883-L893 at 3.6](https://github.com/tmux/tmux/blob/3.6/window-copy.c#L883-L893)). The pane's text shows only the label, so tools that read the text, such as the hint pickers tmux-fingers and tmux-thumbs, never see the target.
	- **Why a relative link fails on a click in Ghostty:** Claude Code prints links to files with a target relative to its working directory, such as `docs/My%20Notes.md`. Ghostty 1.4.0 refuses any OSC 8 target without a scheme and shows "Ghostty Blocked This Link. The target is not an absolute URL with a scheme." ([`UntrustedURL.swift` at v1.4.0](https://github.com/ghostty-org/ghostty/blob/v1.4.0/macos/Sources/Helpers/UntrustedURL.swift)). No setting changes that. The `O` key resolves the target against `#{pane_current_path}` before it opens it, so it works in every terminal.
	- **The dotfiles' change:** [codekiln/dotfiles#285 open the link under the copy-mode cursor with O](https://github.com/codekiln/dotfiles/pull/285) binds `O` in `copy-mode-vi` to `~/.config/tmux/open-link`. The script refuses a local file that could run code, as Ghostty does, and reports what it opened in the status line. Stock `o` keeps its `other-end`.
	- **Tested in [[Ghostty]]:** on 2026-12-04 codekiln pressed `O` in copy mode on a relative Markdown link that Claude Code printed, to a page in a knowledge garden, and the page opened. A mouse click on the same link is still blocked.
	- **Check it yourself:**
		- ~~~sh
		  printf '\e]8;;README.md\e\\the readme\e]8;;\e\\\n'
		  ~~~
		- Enter copy mode, put the cursor on "the readme", and run `tmux display -p '#{copy_cursor_hyperlink} #{pane_current_path}'` from another pane, or press `O`.
