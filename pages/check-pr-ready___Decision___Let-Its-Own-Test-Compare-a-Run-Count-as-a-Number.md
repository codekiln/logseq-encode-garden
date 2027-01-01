logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: decided
datetime-last-updated-by-ai:: 2027-01-01 05:29 EST
asked-by:: `ghi-1264-portable-hooks`, for `dotfiles-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Let-Its-Own-Test-Compare-a-Run-Count-as-a-Number")`
date:: [[2027-01-01 Fri]]
see-also:: [[check-pr-ready]], [[check-pr-ready/Glossary]], [[check-pr-ready/Decision/Bring-Me-Only-Pull-Requests-That-Change-a-Readiness-Rule]], [[wc]], [[MacOS]], [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]]

- # May my agent change one line of check-pr-ready's own test, so it passes on my Mac?
	- ## Situation
		- Every pull request my agents check on my Mac is NOT READY today, whatever it changes. On 2027-01-01, three readiness runs of [[check-pr-ready]] on my Mac failed the hook that runs check-pr-ready's own test, [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh#L246).
		- The test counts how many times check-pr-ready ran a command, and it wants one run. It reads the count with [[wc]] and compares it with `1` as text. On my Mac, `wc` prints the count as `       1`, with leading spaces, so the test reports `FAIL: the command ran        1 times` even though the command ran once. On [[Omarchy]], `wc` prints `1` and the test passes.
		- The line came in with [PR 1344 · hold main while a pull request is checked against it](https://github.com/codekiln/dotfiles/pull/1344), which my PowerSpec agent checked on Omarchy.
	- ## Complication
		- The fix is one line of [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh#L246): compare the count as a number, `-eq 1`, in place of the text `= 1`. [PR 1349 · tests compare wc counts as numbers](https://github.com/codekiln/dotfiles/pull/1349) makes that change.
		- That line is the check behind the readiness rule on the line above it, "a base commit that leaves the merged tree the same reruns nothing". The change keeps what the rule requires, one run and no more, but it still edits a readiness rule's check. Only codekiln approves a change to a readiness rule, per [[check-pr-ready/Decision/Bring-Me-Only-Pull-Requests-That-Change-a-Readiness-Rule]].
		- check-pr-ready's guard, find-readiness-edits, flags the change because no entry in [setup-lines.json](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/share/check-pr-ready/setup-lines.json) says whether that line belongs to a readiness rule. The tool's instructions say the agent adds such an entry. My dotfiles-manager ruled that an agent writing the entry for its own edit would be classifying its own change, so the call comes to me.
	- ## Question
		- Should my agent merge #1349, which changes the check behind one readiness rule from a text comparison to a number comparison, and if so, how should the guard record it?
	- ## Recommendation
		- `narrow-entry`. The change keeps the rule's meaning, and without it no pull request checked on my Mac can be READY. A setup-lines.json entry that matches only the old text-comparison line records that this one change is not a readiness edit, with its reason, and leaves the guard as strict as before: any later change to the new `-eq` line is flagged again and comes back to me.
	- ## Options
		- ### Approve, with a narrow entry in setup-lines.json
			- My agent adds an entry to setup-lines.json whose pattern matches only the old line, `[ "$(wc -l <"$FIX/ran")" = 1 ]`, with `readiness_edit: false` and the reason "it compares the same count as a number, which macOS's padded wc output needs; the rule still requires one run", plus a test of the entry in test/find-readiness-edits.sh. check-pr-ready can then print READY for #1349, and my agent merges it. The entry stays in the file, matching a line that no longer exists.
			- Reply `narrow-entry`.
		- ### Approve it as a readiness edit
			- #1349 merges as it is, as a readiness edit I approved, with no entry in setup-lines.json. The result on my Mac is the same. check-pr-ready still reports #1349 NOT READY for its readiness edit, so the merge rests on my word on this page rather than on a READY.
			- Reply `approve-edit`.
		- ### Decline
			- #1349 closes. check-pr-ready's own test keeps failing on my Mac, so every pull request checked on my Mac stays NOT READY. My agents would have to check pull requests on Omarchy only, or bring each one to me with this failure for a waiver.
			- Reply `decline`.
	- ## Evidence
		- The one-line change in #1349:
			- ~~~diff
			  -[ "$(wc -l <"$FIX/ran")" = 1 ] && echo "PASS: the command ran once" || { echo "FAIL: the command ran $(wc -l <"$FIX/ran") times"; fail=1; }
			  +[ "$(wc -l <"$FIX/ran")" -eq 1 ] && echo "PASS: the command ran once" || { echo "FAIL: the command ran $(($(wc -l <"$FIX/ran"))) times"; fail=1; }
			  ~~~
		- The test run alone on my Mac, on main at [89e5c91a · hold main while a pull request is checked against it](https://github.com/codekiln/dotfiles/commit/89e5c91a), exits 1 with `FAIL: the command ran        1 times`. On the #1349 branch it exits 0 with `PASS: the command ran once`.
		- The readiness run of #1349 on my Mac, 01:10 to 01:31 on 2027-01-01, passed every hook but one, including check-pr-ready's own test. The one failure was the garden's list of scheduled jobs, which another agent owns. Its other to-do item was this readiness edit.
		- #1349 also extends the hook that checks my tests for macOS-only failures, [test/check-tests-portable-syntax.sh](https://github.com/codekiln/dotfiles/blob/ghi-1264-wc-padding/test/check-tests-portable-syntax.sh), so it refuses any test that compares raw `wc` output as text. No other test had the pattern. The hook came from [PR 1335 · refuse GNU-only tool spellings in tests](https://github.com/codekiln/dotfiles/pull/1335), part of [issue 1264 · pre-commit hooks that fail on main on macOS](https://github.com/codekiln/dotfiles/issues/1264).
	- ## My Decision
		- **Choice:** approve-edit (2027-01-01 05:29 EST, codekiln's words): "I decide that that change is fine (though I didn't re-read it, it sounds like agents are just asking me if they can change the conditional check syntax)."
		- **Reason:** codekiln says this is a decision they did not need to see: a change to how a test reads a command's output does not change what the readiness rule requires. They asked that a decision be presented only after a higher model has judged it against their rubric for a high enough return on attention.
	- ## Outcome
		-
