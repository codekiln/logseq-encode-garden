see-also:: [[My/Principle/Dispel Ambiguity]], [[My/AI/Rule/State the Positive]]

- Avoid words that could be interpreted in more than one way.
- # Name the case the reader would see
	- I want to read about the thing that happened, not the category it falls under. "Conversation" or "mergeability" leaves me guessing which case the writer had in mind.
	- [[Example]] [[2026-12-28 Mon]], on [[check-pr-ready]]:
		- Before: "whether a pull request is ready …: its checks, conversation, mergeability and title conventions."
		- After, as I rewrote it: "they lacked a title that meets my standards, had merge conflicts or CI failures, had unresolved PR comments."
- # Keep one name for each thing
	- I want each thing on a page to keep one name all the way through, a name that means to me what it means to the writer. When one word stands for two things, or one thing goes by two names, I can't tell how many things there are.
	- [[Example]] [[2026-12-28 Mon]]: the [[check-pr-ready]] pages said "test case" for a rule in my standard for a ready pull request, and "tests" for the tests CI runs on that pull request. I asked: "how is the reader supposed to separate 'tests' from 'the tests being exercised in the CI in the PR the AI raised?'"
		- Before: "it does when it deletes or changes a test case in `test/check-pr-ready.sh`"
		- After: "A pull request comes to me when it deletes or changes one of the rules of my standard for a ready pull request. `test/check-pr-ready.sh` checks those rules."
- # Say which items a shared word covers
	- When a list shares one word, such as a describing word like "hidden" or a "not", I often can't tell whether the word covers every item or only the nearest one. Write each requirement as its own sentence with its own verb, and say whether it holds by default or always.
	- [[Example]] [[2026-12-31 Thu]]:
		- Before: "with hidden headings and zero counts by default"
		- I couldn't tell whether "hidden" covered the zero counts. One reading shows every zero count by default.
		- After: "Hide headings by default. Omit every zero-count indicator." The word "every" says the zero counts are always hidden.
