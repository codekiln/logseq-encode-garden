logseq-entity:: [[Logseq/Entity/Definition]]

- # Key
	- In this garden, a **Key** page models one logical key on a [[Keyboard/Computer]]: what the key types or does, whatever keyboard layout or operating system is in use. These pages are anchor points for expressing [[Keyshorts]], along with some optional historical commentary on certain special keys.
	- ## One page per logical key
		- A Key page stands for what a key produces, never for where it sits. Layouts move characters between physical keys: on a US QWERTY keyboard `.` and `>` share a key, and on a Dvorak keyboard they do not. A page that merged them would hold only on some keyboards, so `.` is [[Key/Period]] and `>` is [[Key/Greater-Than]].
		- Each character is its own logical key: `;` and `:`, `,` and `<`, `=` and `+`, `7` and `&` each have a page.
		- A letter page covers both cases, because a capital is that letter with [[Key/Shift]] on every layout. `O` is [[⇧]] + [[Key/O]].
		- A key with a dedicated function, such as a modifier, Enter, Escape, an arrow or Page Up, is one page whatever each operating system calls it: Command, Windows and Win are [[Key/Super]]; Option and Meta are [[Key/Alt]]; Return is [[Key/Enter]]. Each label is an alias on that page.
		- A key that a terminal or editor names but no keyboard has is recorded on the page of the key that sends it, with the reasoning on that page. Meta is [[Key/Alt]] because terminals, Emacs and tmux send Meta when Alt or Option is held.
	- ## When we treat something as a Key entity
		- Strong signals: the page represents or refers to a key on a computer keyboard.
		- ### Good Fit
			- modifier keys ([[Key/Super]], [[Key/Alt]], [[Key/Control]], [[Key/Shift]]), special keys ([[Key/Escape]], [[Key/Enter]], Tab, Backspace), letter, number and punctuation keys, function keys (F1–F12).
		- ### Not Key Entity
			- Key combinations, shortcuts, and sequences of multiple keys are modeled by [[Logseq/Entity/Keyshort]].
	- ## Naming and links
		- The page name is the key's most general cross-platform name in words, hyphenated: `Key/Super`, `Key/Alt`, `Key/Greater-Than`, `Key/Page-Up`. File on disk: `pages/Key___<Name>.md`.
		- Page names and file names hold no symbols. A symbol goes in `alias::`.
		- A key that has a standard symbol carries it as a bare alias, and the H1 shows it in parentheses. A character key's symbol is the character itself, such as `:` on [[Key/Colon]] and `>` on [[Key/Greater-Than]].
		- Dedicated-function keys and their symbol aliases:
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
	- ## Binding notation
		- Any page that shows a binding links its keys: a Keyshort page, a question and its answer, a tutorial, a how-to or a journal. A binding is the keys a tool responds to, such as `*` in Vim or `Super+F` in Hyprland. Linking them makes each Key page's backlinks list every page that uses that key.
		- Write the binding in backticks, in the notation the tool itself uses: `<A-m>` in Neovim, `Super+F` in Hyprland, `M-1` in tmux.
		- After the binding, link each key it presses in parentheses. Do this at least once on the page, at the binding's first mention; later mentions on the same page can stay plain.
		- Inside the parentheses:
			- `+` joins keys held down together: `<A-m>` ([[⌥]] + [[Key/M]]), `Super+F` ([[⌘]] + [[Key/F]]), `N` ([[⇧]] + [[Key/N]]).
			- A space separates keys pressed one after another: `g*` ([[Key/G]] [[*]]), `]]` ([[Key/Right-Square-Bracket]] [[Key/Right-Square-Bracket]]).
			- A comma never goes inside the parentheses. It only separates alternative bindings, and each alternative gets its own backticks and its own parentheses: `n` ([[Key/N]]), `N` ([[⇧]] + [[Key/N]]).
		- A key whose Key page has a symbol alias is linked by that symbol: [[⌘]], [[⌥]], [[⌃]], [[⇧]], [[⏎]], [[⎋]], [[↑]], [[↓]], [[←]], [[→]], and characters such as [[:]], [[>]] and [[*]]. Other keys keep their `Key/` name, such as [[Key/F]] and [[Key/Print-Screen]].
		- A character is one logical key, linked as itself: tmux's `:` is [[:]], and `M-+` is [[⌥]] + [[+]]. Writing it as Shift plus the key it shares on a US keyboard would break on other layouts. [[⇧]] appears in a chain only where the tool binds Shift itself, as in `S-Up` ([[⇧]] + [[↑]]), or for a capital letter: `G` is [[⇧]] + [[Key/G]].
		- Link a key only when its Key page exists. A missing key stays as plain text until its Key page is written.
		- `mise run logseq:check-key-links` checks the lines a commit adds, and lefthook runs it before each commit. In a merge, it checks only the lines new to both sides, so merging `main` into a branch does not fail on lines `main` already had. A rebase, `--no-verify` and a merge on GitHub skip the hook, so CI runs the same check with `--base` over every line a pull request adds, in `.github/workflows/pre-commit-checks.yml`. It fails on a Key link to a page that does not exist, on a comma inside the parentheses, on a key linked by its `Key/` name when it has a symbol alias, and on a binding that has no Key links anywhere on the page. It looks for bindings on Keyshort pages and on pages that link a Keyshort or Key page, but not on Key pages or type pages, which talk about keys rather than show bindings. A binding there is a backticked span in Neovim notation such as `<A-m>`, a modifier chain such as `Super+F` or `M-1`, one or two characters, or three characters with at least one that is not a letter or digit. A span that starts with a backslash, a slash or a colon is a pattern or a command, not a binding. The check and its tests are in `mise-tasks/logseq/key-links/`.
		- When a Key page is merged or renamed, the old page name becomes an alias of the surviving page, so old links still land there.
	- ## Finding and deduplicating
		- Before creating a new Key page, grep `pages/Key___*.md` for the key name and check existing `alias::` values for OS labels and symbols.
		- An OS label or symbol already on another Key page is that page, never a new one. A character that shares a physical key with another character on some layout is still its own page.
		- Classify: **existing**, **similar** (check aliases), **new**, or **blocked** (ambiguous name).
	- ## Frontmatter
	  id:: 6a33af25-3c06-4b5c-9e9c-29549aad0b3f
		- Standard [[Logseq/Frontmatter/logseq-entity]] attribution rules
		- Standard [[Logseq/Frontmatter/alias]] rules. A Key page's aliases are its OS labels, its symbol, and the old names of pages merged into it or renamed. Other alternate names go in only when codekiln asks for them, per [[My/AI/Rule/Logseq/No Aliases Unless Asked]].
	- ## Page shape
		- **H1** — key name with its symbol in parens: `# Super (⌘)`, `# Colon (:)`. Omit parens if no standard symbol exists.
		- One sentence directly under H1: what the key is, its labels on each platform, and its primary use.
		- `## Larger Context` — optional; historical origin, OS-specific mapping, terminal emulator notes. Omit when not needed.
	- ## Relationship to other types
		- Every page that shows a binding, a [[Logseq/Entity/Keyshort]] page included, links Key instances in parentheses after it, as **Binding notation** above describes.
		- A Key page is not itself a shortcut; it models the key component only.
