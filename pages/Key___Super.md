logseq-entity:: [[Logseq/Entity/Key]]
alias:: [[⌘]], [[Key/Command]], [[Key/Mac/Command]], [[Key/Mac/Command (⌘)]], [[Key/Windows]], [[Key/Win]]

- # Super (⌘)
	- Modifier key labeled Command (`⌘`) on Mac keyboards and with the Windows logo on PC keyboards; on Linux desktops such as [[Omarchy]] it starts most window-manager shortcuts.
	- ## Larger Context
		- ### One key, three labels
			- Both labels report the same key code to the computer: USB HID calls it "Left GUI" or "Right GUI". Linux reads a Mac's Command key as Super, and Windows reads it as the Windows key.
			- On a Mac keyboard this key sits beside the space bar. On a PC keyboard, Alt sits there and the Windows key is one further out.
		- ### Origin of ⌘
			- Introduced by Apple in 1984 with the original Macintosh. The ⌘ symbol (the "Place of Interest" sign, U+2318) was chosen by Susan Kare. Steve Jobs wanted to avoid overloading the Apple logo, so a new symbol was picked from a Scandinavian road sign.
		- ### macOS role
			- `⌘` is the primary modifier for app-level shortcuts: `⌘C` (copy), `⌘V` (paste), `⌘Z` (undo), `⌘Q` (quit), `⌘Tab` (app switcher).
			- Most cross-platform apps document a shortcut as `Ctrl` on Windows and Linux and `⌘` on macOS. Same action, different physical keys: [[Key/Control]] there, Super here.
		- ### In terminals
			- Terminal emulators on macOS do **not** forward `⌘` to the shell; the GUI layer takes it. Terminal programs see [[Key/Control]] and [[Key/Alt]] (as Meta), never Super.
			- [[Emacs]] writes Super as `s-`.
		- ### Notation
			- | Notation | Meaning |
			  |----------|---------|
			  | `⌘` | Command key symbol on macOS |
			  | `Cmd` | Common text abbreviation on macOS |
			  | `Super`, `SUPER` | Linux and Hyprland name |
			  | `Win` | Windows name |
			  | `Meta` / `M-` | **Not** this key in terminals and Emacs — see [[Key/Alt]] |
