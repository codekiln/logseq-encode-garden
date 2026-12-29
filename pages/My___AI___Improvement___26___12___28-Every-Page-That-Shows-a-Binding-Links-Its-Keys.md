logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-28 Mon]]
week:: 2026-W53

- ## Situation
	- A [[Logseq/Entity/Key]] page stands for one key, such as [[Key/N]] or [[⇧]]. A [[Logseq/Entity/Keyshort]] page stands for one keyboard shortcut. Its "Binding notation" section said to write a binding in backticks and link the keys it presses in parentheses after it, so each Key page's backlinks list every shortcut that uses that key.
- ## Complication
	- The question page [[vim/Q/How-can-I-go-to-the-next-and-previous-occurrence-of-the-word-under-the-cursor-in-vim-neovim-or-LazyVim]] shows bindings such as `*` ([[*]]), `#` ([[#]]), `n` ([[Key/N]]), `]]` ([[Key/Right-Square-Bracket]] [[Key/Right-Square-Bracket]]). Before this change it linked a Key page only once, in its last line, and none of these.
	- The rule was written on the Keyshort type and said it was for Keyshort pages: Key's own page read "[[Logseq/Entity/Keyshort]] pages link Key instances in parentheses after a binding". Logseq/Entity/Question and the skills that write question pages said nothing about keys. The worker that wrote the page, in [codekiln/logseq-encode-garden#1043 · word under the cursor Q page and Keyshort cards](https://github.com/codekiln/logseq-encode-garden/pull/1043), followed Binding notation on its Keyshort pages and nowhere else.
	- No hook or check looked at bindings, so nothing caught it. Nothing caught two links to Key pages that did not exist, [[Key/3]] and [[Key/8]], either.
	- codekiln, 2026-12-28 evening: "lately i've been trying to get my agents to speak in terms of Key entities. Can you research and then let me know why no key entities were linked in this page about keyshorts?"
- ## Question
	- How does every page that shows a binding link its keys, without an agent having to remember a rule filed under another entity type?
- ## Answer
	- Binding notation now lives on [[Logseq/Entity/Key]] and holds on any page that shows a binding: a Keyshort page, a question and its answer, a tutorial or a journal. Each binding's keys are linked at least once on the page, at its first mention. Keyshort and Question point to it.
	- One way to write the keys: a plus sign joins keys held down together, as in `N` ([[⇧]] + [[Key/N]]); a space separates keys pressed one after another, as in `g*` ([[Key/G]] [[*]]); a comma only separates alternative bindings, each with its own parentheses.
	- A check, `mise run logseq:check-key-links`, runs before each commit on the lines it adds, so the rule no longer depends on an agent reading it. This follows [[My/AI/Rule/Rules-Start-Dynamic-and-Latch-Static]]: the same miss showed up across many pages, since only a handful of the 42 question pages that link a Keyshort page link any Key page.
	- The class of mistake: a rule filed under the entity type where it was first written, when it governs content that pages of every type show, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]]. Bindings on a question page are the example.
- ## Where it lives
	- [codekiln/logseq-encode-garden#1046 · check that bindings link their keys](https://github.com/codekiln/logseq-encode-garden/pull/1046): the check, its tests, the rule's move, and the fixed pages.
	- [[Logseq/Entity/Key]], section Binding notation: the rule.
	- `mise-tasks/logseq/key-links/lib/check_key_links.py` and the `logseq-key-links` entry in `lefthook.yml`: the check.
- ## How it is checked
	- lefthook runs `logseq:check-key-links` on every commit that changes pages or journals, and fails on an added binding with no Key links, a Key link to a missing page, a key linked by name when it has a symbol alias, or a comma inside the key group.
	- `mise-tasks/logseq/key-links/lib/test_check_key_links.py` tests the check, and the workflow `.github/workflows/logseq-key-links.yml` runs those tests on each pull request that changes it.
