see-also:: [[My/Principle/Dispel Ambiguity]]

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
		- After: "A pull request comes to me when it deletes or changes one of the rules of my standard for a ready pull request. Those rules are written as tests in `test/check-pr-ready.sh`, and they are not the tests CI runs on the pull request."
