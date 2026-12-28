logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-28 15:28 EST
asked-by:: `ghi-1140-pr-ready-stale-head`, for `dot-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Need-codekiln-Only-for-a-Deleted-Test-Case-or-Requirement")`
date:: [[2026-12-28 Mon]]
see-also:: [[check-pr-ready]], [[check-pr-ready/Explanation/How-a-Pull-Request-Reaches-codekiln]], [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]], [[My/AI/Rule/Rules-Start-Dynamic-and-Latch-Static]]

- # Should check-pr-bar decide which pull requests need codekiln's decision, as described below?
	- ## Situation
		- Two merged pull requests in the dotfiles history changed `test/check-pr-ready.sh` or `.github/pr-ready.json`. Under the proposed trigger, neither would have needed codekiln's decision:
			- [codekiln/dotfiles#1003 · check-pr-ready before naming a PR to codekiln](https://github.com/codekiln/dotfiles/pull/1003) created both files. One of its own commits rewrote cases the same pull request had just added, but the pull request as a whole deleted no case that existed on `main`.
			- [codekiln/dotfiles#1049 · an agent-signed comment is not codekiln's](https://github.com/codekiln/dotfiles/pull/1049) only added cases. `check-pr-bar 1049` prints: "It deletes or changes no test case in test/check-pr-ready.sh and removes no requirement from .github/pr-ready.json, so it goes through ordinary review."
		- Today [[check-pr-ready]] sends codekiln every pull request that touches any of its files: the check, `check-pr-title`, their tests, `.github/pr-ready.json` or the rule page. [codekiln/dotfiles#1143 · check the head merged into its base's tip](https://github.com/codekiln/dotfiles/pull/1143) only adds a way for a pull request to fail, and it still needed a Human Decision.
	- ## Complication
		- codekiln narrowed the trigger, relayed by dot-manager on 2026-12-28. The scope, in their words: a pull request needs codekiln's decision when it deletes or changes an existing test case in check-pr-ready's own test file (`test/check-pr-ready.sh`), or removes a requirement from a repository's `.github/pr-ready.json`. Everything else merges with ordinary review: the check's code, refactors, new tests, new requirements, and wording on the rule page. The existing tests, which must still pass unchanged, are the guard on the code. Nothing outside those two files is ever in scope.
		- codekiln asked that a check, not an agent's judgment, make the call. [codekiln/dotfiles#1156 · only a deleted test case needs codekiln](https://github.com/codekiln/dotfiles/pull/1156) adds that check, `check-pr-bar`. codekiln hasn't reviewed how it decides, and the pull request itself deletes test cases from `test/check-pr-ready.sh`, so it comes here.
	- ## Question
		- May [codekiln/dotfiles#1156](https://github.com/codekiln/dotfiles/pull/1156) merge, so that `check-pr-bar` decides, by the tests below, which pull requests need codekiln's decision?
	- ## Recommendation
		- `merge`. Each test reads two files and compares them line by line or key by key, so its answer can be checked by hand. In the dotfiles history it would have sent codekiln nothing, and today it would have sent [codekiln/dotfiles#1143](https://github.com/codekiln/dotfiles/pull/1143) through ordinary review. Once this merges, #1143 merges through ordinary review after the fix for [codekiln/dotfiles#1139 · Cursor trust test fails on every PR](https://github.com/codekiln/dotfiles/issues/1139) lands and its pre-commit hooks pass.
	- ## The tests check-pr-bar applies
		- It compares each file as it stood where the pull request branched from `main` with the pull request's latest commit.
		- ### A test case in test/check-pr-ready.sh is gone or different
			- A test case is one `expect` command in `test/check-pr-ready.sh`, with its continuation lines. When a case from the branch point isn't in the pull request word for word, the pull request needs codekiln's decision.
			- Lines removed in the same block of the diff as that case, such as the loop around it, count as part of the case.
			- Real example, [codekiln/dotfiles#1156](https://github.com/codekiln/dotfiles/pull/1156) itself removes these lines:
				- ~~~diff
				  -for path in .github/pr-ready.json chezmoi/dot_local/bin/executable_check-pr-ready \
				  -  chezmoi/dot_local/bin/executable_check-pr-title test/check-pr-ready.sh \
				  -  pages/My___AI___Rule___Bring-Me-Only-What-I-Can-Act-On.md; do
				  -  files="[{\"path\":\"$path\"}]"
				  -  pr "$good_title" MERGEABLE false "$green" '[]'
				  -  expect "a pull request that changes $path is never ready" 1 "changes the readiness bar ($path)" "Human Decision"
				  -done
				  ~~~
			- `check-pr-bar 1156` prints:
				- ~~~
				  It needs codekiln's decision, because it:
				    - deletes or changes the test case `expect "a pull request that changes $path is never ready" 1 "changes the readiness bar ($path)" "Human Decision"` in test/check-pr-ready.sh
				  ~~~
		- ### A requirement in .github/pr-ready.json is gone or different
			- A requirement is a key, a value or a list item in `.github/pr-ready.json`. When one from the branch point is missing or different in the pull request, or the file is deleted, the pull request needs codekiln's decision. Adding a key or a list item goes through ordinary review.
			- No pull request has done this, so the example comes from a run against the fixtures of `test/check-pr-bar.sh`: the branch point holds `{"local_gate": "lefthook run pre-commit --all-files"}`, the dotfiles' real declaration, and the pull request leaves `{}`. `check-pr-bar` prints:
				- ~~~
				  It needs codekiln's decision, because it:
				    - removes the requirement local_gate from the declaration in .github/pr-ready.json
				  ~~~
			- With `"required_labels": ["ready"]` added and `local_gate` kept, it prints: "It deletes or changes no test case in test/check-pr-ready.sh and removes no requirement from .github/pr-ready.json, so it goes through ordinary review."
		- ### Everything else goes through ordinary review
			- A change to the check's code, a new test case, a new requirement, a change to the rule page, and a blank line or comment removed from `test/check-pr-ready.sh`.
			- Real example: [codekiln/dotfiles#1143](https://github.com/codekiln/dotfiles/pull/1143) changes check-pr-ready's code and adds cases and setup lines to `test/check-pr-ready.sh`. `check-pr-bar 1143` prints: "It deletes or changes no test case in test/check-pr-ready.sh and removes no requirement from .github/pr-ready.json, so it goes through ordinary review."
		- ### When no test fits, the pull request goes back to its author
			- A line removed from `test/check-pr-ready.sh` outside every test case, such as setup that a case reads, may or may not change what a case tests. `check-pr-bar` looks it up in a rules file, `bar-rules.json`, where each rule names a pattern and says whether such a line needs codekiln's decision. The file starts empty.
			- When no rule matches, check-pr-ready lists a to-do item for the agent that made the pull request, never a Human Decision. The agent adds a rule and a test for it in `test/check-pr-bar.sh`, in the same pull request, and runs the check again; the next pull request with that kind of line reuses the rule.
			- Real example: the first version of [codekiln/dotfiles#1143](https://github.com/codekiln/dotfiles/pull/1143) rewrote the setup lines that build the test's scratch repository. `check-pr-bar 1143` printed, once for each removed line:
				- ~~~
				  Its author has to place a change before anyone can say whether it needs codekiln's decision:
				    - it removes or changes the line `git -C "$clone" -c user.name=t -c user.email=t@t commit -q --allow-empty -m base` in test/check-pr-ready.sh, outside any test case, and no rule in bar-rules.json says whether that changes a test case. Add a rule that places it, with a case in test/check-pr-bar.sh, and run check-pr-ready again
				  ~~~
			- The agent kept the old setup lines and added the new ones after them, and the next run printed the ordinary-review line above.
	- ## Options
		- ### Let check-pr-bar decide, as above
			- [codekiln/dotfiles#1156](https://github.com/codekiln/dotfiles/pull/1156) merges, then [codekiln/logseq-encode-garden#1034 · check-pr-ready asks codekiln only for a deleted test case or requirement](https://github.com/codekiln/logseq-encode-garden/pull/1034) with the rule page, the flowchart and [[My/AI/Rule/Rules-Start-Dynamic-and-Latch-Static]].
			- Cost: a change to the check's code that weakens it while every existing test case still passes goes through ordinary review. The test cases are the guard; a weakness they miss is a missing test case.
			- Reply `merge`.
		- ### Keep sending every change to check-pr-ready's files to codekiln
			- Nothing changes. [codekiln/dotfiles#1143](https://github.com/codekiln/dotfiles/pull/1143) and every later refactor, new test or reworded rule line comes to codekiln as a Human Decision.
			- Reply `keep`.
	- ## Evidence
		- The check: [chezmoi/dot_local/bin/executable_check-pr-bar](https://github.com/codekiln/dotfiles/blob/ghi-1154-bar-tightens-merges/chezmoi/dot_local/bin/executable_check-pr-bar) and its tests, [test/check-pr-bar.sh](https://github.com/codekiln/dotfiles/blob/ghi-1154-bar-tightens-merges/test/check-pr-bar.sh).
		- The OpenSpec change: [openspec/changes/decide-only-lowered-bar](https://github.com/codekiln/dotfiles/tree/ghi-1154-bar-tightens-merges/openspec/changes/decide-only-lowered-bar).
		- The history count: every commit on `main` that touched `test/check-pr-ready.sh` or `.github/pr-ready.json`, replayed with the same comparison `check-pr-bar` makes.
		- This page replaces [[check-pr-ready/Decision/Run-the-Local-Gate-on-What-Would-Land]].
	- ## My Decision
		- **Choice:**
		- **Reason:**
	- ## Outcome
		-
