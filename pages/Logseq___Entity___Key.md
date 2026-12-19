logseq-entity:: [[Logseq/Entity/Definition]]

- # Key
	- In this garden, a **Key** page models one physical key on a [[Keyboard/Computer]]: the key a finger presses, whatever each operating system or keyboard prints on it. These pages are anchor points for expressing [[Keyshorts]], along with some optional historical commentary on certain special keys.
	- ## One page per physical key
		- A key is identified by the key code the keyboard sends, which the USB HID standard names. The Command key on a Mac and the Windows key on a PC send the same code ("GUI"), so both are [[Key/Super]]. Option and Alt send the same code, so both are [[Key/Alt]].
		- Each OS label of a key is an alias on its one page: Command, Windows and Win on [[Key/Super]]; Option and Meta on [[Key/Alt]]; Return on [[Key/Enter]].
		- A character typed with [[Key/Shift]] belongs to the key it shares: `&` on [[Key/7]], `:` on [[Key/Semicolon]], `<` on [[Key/Comma]], `>` on [[Key/Period]], `+` on [[Key/Equals]]. Shared keys follow the US keyboard layout. The character's name is an alias of that key's page.
		- A key that a terminal or editor names but no keyboard has is recorded on the page of the key that sends it, with the reasoning on that page. Meta is [[Key/Alt]] because terminals, Emacs and tmux send Meta when Alt or Option is held.
	- ## When we treat something as a Key entity
		- Strong signals: the page represents or refers to a key on a computer keyboard.
		- ### Good Fit
			- modifier keys ([[Key/Super]], [[Key/Alt]], [[Key/Control]], [[Key/Shift]]), special keys ([[Key/Escape]], [[Key/Enter]], Tab, Backspace), letter, number and punctuation keys, function keys (F1–F12).
		- ### Not Key Entity
			- Key combinations, shortcuts, and sequences of multiple keys are modeled by [[Logseq/Entity/Keyshort]].
	- ## Naming and links
		- The page name is the key's most general cross-platform name in words: `Key/Super`, `Key/Alt`, `Key/Semicolon`, `Key/Page-Up`. File on disk: `pages/Key___<Name>.md`.
		- Page names and file names hold no symbols. A symbol goes in `alias::`.
		- A key that has a standard symbol carries it as a bare alias, and the H1 shows it in parentheses:
			- | Key page | Symbol alias |
			  |----------|--------------|
			  | [[Key/Super]] | `⌘` |
			  | [[Key/Alt]] | `⌥` |
			  | [[Key/Control]] | `⌃` |
			  | [[Key/Shift]] | `⇧` |
			  | [[Key/Enter]] | `⏎` |
			  | [[Key/Escape]] | `⎋` |
			  | [[Key/Arrow/Up]], [[Key/Arrow/Down]], [[Key/Arrow/Left]], [[Key/Arrow/Right]] | `↑`, `↓`, `←`, `→` |
		- A shortcut written as a chain of keys links each key by its symbol alias where one exists, and by its `Key/` name otherwise: [[⌘]] + [[⌃]] + [[⌥]] + [[Key/C]]. Letter keys keep the `Key/` prefix because a bare letter names other pages.
		- When two Key pages merge, the removed page name becomes an alias of the surviving page, so old links still land there.
	- ## Finding and deduplicating
		- Before creating a new Key page, grep `pages/Key___*.md` for the key name and check existing `alias::` values for OS labels, symbols and shifted characters.
		- A label, symbol or character that another Key page already sends is that page, never a new one.
		- Classify: **existing**, **similar** (check aliases), **new**, or **blocked** (ambiguous name).
	- ## Frontmatter
	  id:: 6a33af25-3c06-4b5c-9e9c-29549aad0b3f
		- Standard [[Logseq/Frontmatter/logseq-entity]] attribution rules
		- Standard [[Logseq/Frontmatter/alias]] rules. A Key page's aliases are its OS labels, its symbol, the characters it types with [[Key/Shift]], and the names of pages merged into it. Other alternate names go in only when codekiln asks for them, per [[My/AI/Rule/Logseq/No Aliases Unless Asked]].
	- ## Page shape
		- **H1** — key name with its symbol in parens: `# Super (⌘)`, `# Shift (⇧)`. Omit parens if no standard symbol exists.
		- One sentence directly under H1: what the key is, its labels on each platform, and its primary use.
		- `## Larger Context` — optional; historical origin, OS-specific mapping, terminal emulator notes. Omit when not needed.
	- ## Relationship to other types
		- [[Logseq/Entity/Keyshort]] pages link Key instances in parentheses after a binding, as its Binding notation section describes.
		- A Key page is not itself a shortcut; it models the key component only.
