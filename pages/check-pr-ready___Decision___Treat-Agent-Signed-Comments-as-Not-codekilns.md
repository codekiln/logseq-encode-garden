logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-28 15:11 EST
asked-by:: `ghi-1048-pr-ready-agent-comments`, for `dot-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-sonnet-5-5", search="Treat-Agent-Signed-Comments-as-Not-codekilns")`
date:: [[2026-12-22 Wed]]
see-also:: [[check-pr-ready]], [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]]

- # Should check-pr-ready skip comments that start with "AI (" as not codekiln's?
	- ## Situation
		- [[check-pr-ready]] gave a false NOT READY on [codekiln/logseq-gardener#1527](https://github.com/codekiln/logseq-gardener/pull/1527). The last conversation comment was an answer posted from codekiln's account by an agent, starting `AI (codekiln-review): `. The check counts the last conversation comment whatever its author, and no push came after it, so it read as an unanswered comment from codekiln.
		- Agents post from codekiln's own account, so the login can't tell an agent's comment from codekiln's. The only convention that existed was the `AI (` prefix of the `codekiln-review` skill, which [dotfiles#1021 · retire the codekiln-review skill](https://github.com/codekiln/dotfiles/pull/1021) has since retired. No remaining skill or garden rule names one.
		- [dotfiles#1049 · fix(pr-ready): an agent-signed comment is not codekiln's](https://github.com/codekiln/dotfiles/pull/1049) fixes it: the check skips a comment whose body starts with `AI (` and counts one as an answer to the human comments before it, the global rule tells every agent that posts from your account to start with `AI (<who>): `, and a test covers a codekiln comment and a signed one from the same login. Issue [dotfiles#1048 · check-pr-ready counts an agent's comment posted from codekiln's account as codekiln's own](https://github.com/codekiln/dotfiles/issues/1048) asked for it.
	- ## Complication
		- The pull request changes `check-pr-ready` and its test, which the spec treats as the bar itself, so it never prints READY and reaches codekiln only as this decision. The merge is codekiln's go.
		- Its local gate also fails, for reasons that are unrelated to this change: `lefthook run pre-commit --all-files` fails 5 jobs on this Omarchy machine (missing `omarchy-configs.toml` entries, an update warning-count test, ghostty and launchd tests). They are filed as [dotfiles#1056 · lefthook pre-commit --all-files fails 5 jobs on Omarchy](https://github.com/codekiln/dotfiles/issues/1056). That is explained here, not waived: only codekiln can waive the gate item, in their own words. The change's own hooks passed on every commit, and the one gate failure that touched its files, `test/claude-code-trust-ghq.sh`, is fixed in the pull request.
	- ## Update
		- The gate failures are fixed: [dotfiles#1064 · fix the --all-files gate](https://github.com/codekiln/dotfiles/pull/1064) and [dotfiles#1071 · change the tests](https://github.com/codekiln/dotfiles/pull/1071) landed on main, and the pull request is rebased on them. Only the change to the bar remains, so `merge` and `wait` now differ only in whether the gate item is re-checked: `wait` is no longer needed for #1056.
	- ## Question
		- May the pull request merge, with the `AI (<who>): ` convention as the way agents mark comments posted from your account, and if so, before or after the gate is fixed?
	- ## Recommendation
		- `wait`. The convention is the cheapest one that works: one prefix agents already wrote, no new account, nothing hidden, and the check keys on the prefix and not on one skill's label. Merging after [dotfiles#1056](https://github.com/codekiln/dotfiles/issues/1056) is fixed keeps the rule that a failing gate item is fixed, not waived. If a false NOT READY costs you more than waiting, `merge` waives only the gate item and is yours to say.
	- ## Options
		- ### Merge after the gate is fixed
			- The pull request waits for [dotfiles#1056](https://github.com/codekiln/dotfiles/issues/1056); a worker fixes it, then this pull request merges on your go in my pane. No item is waived.
			- Cost: until then `check-pr-ready` keeps giving false NOT READY on pull requests with an agent's last comment. Agents keep replying in threads, which the check doesn't read, so the damage is the occasional chase.
			- Reply `wait`.
		- ### Merge now
			- The pull request merges now, with the failing gate item waived by you, in your words. The false NOT READY stops today.
			- Cost: you waive a gate item whose failures are real, if unrelated, so a regression in this change's area would not show on this machine's gate.
			- Reply `merge`.
		- ### A different marker
			- Reject the `AI (` prefix. Alternatives: a hidden HTML comment at the end of the body, which no agent writes today and a reader never sees; or a separate GitHub account for agents, which removes the problem and costs a new identity, token and sign-in for each harness.
			- Say which, in `## My Decision`.
			- Reply `other`.
	- ## Evidence
		- The false NOT READY: `check-pr-ready 1527 --repo codekiln/logseq-gardener` before the fix, the comments [one](https://github.com/codekiln/logseq-gardener/pull/1527#issuecomment-7961627176) and [two](https://github.com/codekiln/logseq-gardener/pull/1527#issuecomment-7961740711), posted 2026-12-22 17:52 and 17:56 UTC from `codekiln`, each starting `AI (codekiln-review): `.
		- The convention's only user was the retired skill's fetch script, which kept comments that "open a thread and carry no `AI (` prefix".
		- [openspec/specs/pr-ready-check/spec.md](https://github.com/codekiln/dotfiles/blob/ghi-1048-pr-ready-agent-comments/openspec/specs/pr-ready-check/spec.md), scenario "An agent's comment from codekiln's account".
		- `check-pr-ready 1049` on the pull request: the bar item, and gate item (a) citing the `lefthook --all-files` failures filed in [dotfiles#1056](https://github.com/codekiln/dotfiles/issues/1056).
	- ## My Decision
		- **Choice:**
		- **Reason:**
	- ## Outcome
		- [dotfiles#1049 · fix(pr-ready): an agent-signed comment is not codekiln's](https://github.com/codekiln/dotfiles/pull/1049) merged on 2026-12-25 at 11:15 UTC, with the `AI (<who>): ` convention. No choice was recorded under `## My Decision`, so this page does not say which option codekiln picked or whether they would decide the same way again.
