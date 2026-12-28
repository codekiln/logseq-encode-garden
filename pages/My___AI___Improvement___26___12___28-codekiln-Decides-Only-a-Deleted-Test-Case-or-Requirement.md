logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-28 Mon]]
week:: 2026-W53

- ## Situation
	- [[check-pr-ready]] in codekiln's dotfiles says whether a pull request may be named to codekiln. Until now it sent codekiln, as a Human Decision, every pull request that touched any of its own files: the check, `check-pr-title`, their tests, a repository's `.github/pr-ready.json` and the rule page [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]].
- ## Complication
	- [codekiln/dotfiles#1143 · check the head merged into its base's tip](https://github.com/codekiln/dotfiles/pull/1143) only added a way for a pull request to fail, and it still needed codekiln's decision. A first fix had an agent judge whether a change lowered the bar. On 2026-12-28 codekiln said, relayed through dot-manager: "it sounds a bit like you're leaving a lot up to judgment. in general, all of my AI rules should start dynamic and gradually slide towards deterministic with dynamic programming." On sending a case the check can't decide to them: "this sounds like a great way for lazy agents to CYOA and put more on my shoulders." They then narrowed the trigger to a deleted or changed test case in `test/check-pr-ready.sh` or a requirement removed from a `.github/pr-ready.json`.
- ## Question
	- Which changes to check-pr-ready need codekiln's decision, and who decides that?
- ## Answer
	- A pull request needs codekiln's decision only when it deletes or changes an existing test case in `test/check-pr-ready.sh`, or removes a requirement from a repository's `.github/pr-ready.json`. Every other change merges through ordinary review; the existing test cases guard the check's code.
	- `check-pr-bar` decides, by comparing those two files where the pull request branched with its head. A removed line it has no rule for becomes a to-do item for the agent that made the change, which adds the rule and a test in the same pull request.
	- The class it fixes: a call that rests on an agent's reading, and a case nobody has decided that lands on codekiln. [[My/AI/Rule/Rules-Start-Dynamic-and-Latch-Static]] states the general rule, with this check as its first example.
- ## Where it lives
	- [codekiln/dotfiles#1156 · only a deleted test case needs codekiln](https://github.com/codekiln/dotfiles/pull/1156) adds `check-pr-bar`, its rules file and tests, and has check-pr-ready and two skills use it.
	- [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]] names the two triggers and the check; [[check-pr-ready/Explanation/How-a-Pull-Request-Reaches-codekiln]] draws the process.
	- [[check-pr-ready/Decision/Need-codekiln-Only-for-a-Deleted-Test-Case-or-Requirement]] brought the change to codekiln.
- ## How it is checked
	- `test/check-pr-bar.sh` and `test/check-pr-ready.sh` in the dotfiles run in the pre-commit hooks: a deleted or changed case and a removed requirement need codekiln, a new case, a new requirement and a code change go through review, and an unplaced removed line becomes the author's to-do item, not a Human Decision.
