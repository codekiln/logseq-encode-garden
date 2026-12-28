see-also:: [[My/Principle/Dispel Ambiguity]]

- Avoid words that could be interpreted in more than one way.
- # Name the case the reader would see
	- A category noun, such as "conversation", "mergeability" or "state", leaves the reader to guess which case the writer meant. Name the case: what a person would see on the screen, in the log or in the pull request.
	- [[Example]] [[2026-12-28 Mon]], on [[check-pr-ready]]:
		- Before: "whether a pull request is ready …: its checks, conversation, mergeability and title conventions."
		- After: "they lacked a title that meets my standards, had merge conflicts or CI failures, had unresolved PR comments."
- # Call each thing by one name, and keep it
	- Before a page uses a name for something, ask what else a reader could take it for. Pick a name whose common meaning is the one you mean, and when the common meaning is wider, narrow it where the name first appears, as in "a readiness rule, one `expect` line in `test/check-pr-ready.sh`".
	- When the same text already uses your word for a related thing, choose a different name for one of the two things.
	- Use that name every time the thing comes up on the page and on the pages around it. A second name or a stand-in, such as "its files" or "the check", leaves the reader to work out whether two names mean one thing. One word used for two things leaves the reader to work out which thing is meant.
	- A metaphor in a name is a second meaning the reader has to set aside; see [[My/Pref/Writing/Avoid Distractors such as Awkward or Superfluous Metaphors]].
	- [[Example]] [[2026-12-28 Mon]], on [[check-pr-ready]] and its Decision pages. I said: "This whole thing is so filled with unintentional double entendres and opportunities for misunderstanding." Agents then wrote a [glossary for check-pr-ready](https://github.com/codekiln/dotfiles/blob/main/openspec/specs/pr-ready-check/GLOSSARY.md) in my dotfiles, beside its specification; each "After" below comes from it.
		- "test case" read as any unit test, where it meant one `expect` line in `test/check-pr-ready.sh`. After: **readiness rule**, one rule of my standard for a ready pull request.
		- "tests" named two things: my standard for a ready pull request, written as test code in `test/check-pr-ready.sh`, and the tests CI runs on the pull request. I asked: "how is the reader supposed to separate 'tests' from 'the tests being exercised in the CI in the PR the AI raised?'"
			- After: **readiness rule** for the first, and **a pull request's own tests** for the second.
		- "bar" in `check-pr-bar` is a metaphor for the standard a pull request must meet, and reads as a bar chart or a status bar. After: the program is renamed **find-readiness-edits**, for what it does.
		- "decision" named three things at once: my call, the Human Decision page that brings it, and what `check-pr-bar` concludes about a pull request. After: **Human Decision page** for the page, and find-readiness-edits "finds and lists" instead of deciding.
		- "every pull request that touched any of its own files: the check, `check-pr-title`, their tests" made the reader resolve *its*, *the check* and *their* before learning which files were meant.
