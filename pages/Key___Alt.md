logseq-entity:: [[Logseq/Entity/Key]]
alias:: [[⌥]], [[Key/Option]], [[Key/Meta]], [[Key/Meta (M-)]]

- # Alt (⌥)
	- Modifier key labeled Alt on PC keyboards and Option (`⌥`) on Mac keyboards; terminals, [[Emacs]], [[tmux]] and readline call it Meta and write it `M-`.
	- ## Larger Context
		- ### Why Meta lives on this page
			- No modern keyboard has a physical Meta key. Every use of Meta in this garden is the terminal or Emacs Meta (`M-x`, `M-+`, `<A-m>` in Neovim), which terminal emulators send when Alt or Option is held.
			- X11 can also map Meta to the Super key, but nothing in this garden uses Meta that way. Super is [[Key/Super]].
		- ### Origin
			- The Meta key originated on Unix and Lisp-machine keyboards (Sun, Symbolics). Terminal emulators map it to `Alt` or `Option`.
		- ### macOS mapping
			- **`Option (⌥)`** is Meta in terminal emulators (iTerm2, Kitty, Alacritty, WezTerm, [[Ghostty]]) once configured: in iTerm2, set *Left Option key* → **Esc+**; in Ghostty, `macos-option-as-alt = true`.
			- **`Command (⌘)`** is [[Key/Super]]; terminal apps do **not** see it as Meta. Most `⌘` combinations are taken by the OS before they reach the terminal.
		- ### Notation
			- | Notation | Meaning |
			  |----------|---------|
			  | `⌥` | Option key symbol on macOS |
			  | `M-x` | Meta+x (press `Alt`/`Option`+x, or press `Esc` then `x`) |
			  | `<A-x>`, `<M-x>` | Alt+x in [[vim]] / [[nvim]] key notation |
			  | `ESC x` | Meta+x as two separate keystrokes (fallback when Option isn't forwarded as Esc+) |
		- ### Related modifier keys
			- **[[Key/Super]]** — Command (`⌘`) on macOS, the Windows key on PC keyboards. Used in GUI window managers and Emacs (`s-`).
			- **[[Key/Hyper]]** — a fourth modifier from the Lisp-machine era; rarely present on modern hardware. Some Emacs users remap Caps Lock to Hyper (`H-`).
			- **[[Key/Control]]** — standard `Ctrl` modifier across all platforms (`C-`).
		- ### Where `M-` appears
			- [[tmux]] — `bind-key -T prefix M-1` through `M-7` select pane layouts.
			- [[Emacs]] — pervasive `M-x`, `M-f`, `M-b`, etc.
			- Readline/shell — `M-f` (forward word), `M-b` (backward word), `M-.` (insert last argument).
