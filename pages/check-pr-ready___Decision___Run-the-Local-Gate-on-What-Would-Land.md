logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: superseded
datetime-last-updated-by-ai:: 2026-12-28 15:28 EST
asked-by:: `ghi-1140-pr-ready-stale-head`, for `dot-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Run-the-Local-Gate-on-What-Would-Land")`
date:: [[2026-12-28 Mon]]
see-also:: [[check-pr-ready]], [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]], [[lefthook]]

- # Should check-pr-ready run its local gate on the pull request merged into its base, instead of on the head as it stands?
	- ## Situation
		- Since 2026-12-22, two OOM kills on this Omarchy laptop came from a test run by [[check-pr-ready]], and the journal shows no other OOM kill in that time: 2026-12-22 at 20:32 and 2026-12-28 at 13:29. Each raised Omarchy's out-of-memory notice and left a capture in `~/.cache/oom-evidence`. [codekiln/dotfiles#1129 · Test OOM kills are still captured after #1071](https://github.com/codekiln/dotfiles/issues/1129) traced both.
		- [[check-pr-ready]] has a local gate for repositories without CI. For the dotfiles, the base branch's `.github/pr-ready.json` declares it:
			- ~~~json
			  {"local_gate": "lefthook run pre-commit --all-files"}
			  ~~~
		- Today the check runs that gate in a scratch worktree checked out at the pull request's head, as it stands.
	- ## Complication
		- A head that branched before a fix on `main` still holds the code the fix replaced. Both kills came from a head older than [codekiln/dotfiles#1071 · run live-kill tests through memtest](https://github.com/codekiln/dotfiles/pull/1071): its copy of `test/tmux-scope-memoryhigh-pressure.sh` killed a real process outside `test/lib/memtest.sh`. [codekiln/dotfiles#1140 · check-pr-ready runs its gate on a stale head](https://github.com/codekiln/dotfiles/issues/1140) names the class: a check of a pull request runs code its base branch has already replaced.
		- `check-pr-ready` on the pull request lists one more item besides the bar: its gate fails one job, `agent-trust`, the Cursor trust test that fails on every pull request until [codekiln/dotfiles#1139 · Cursor trust test fails on every PR](https://github.com/codekiln/dotfiles/issues/1139) is fixed. A worker is fixing it. The pull request merges only after that fix lands, is merged in, and the gate passes, so `merge` waives nothing.
		- Any fix changes the readiness bar of [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]], and that rule says a change to the bar reaches codekiln only as a Human Decision. So the pull request that carries the fix never prints READY and merges only on codekiln's go.
	- ## Question
		- May [codekiln/dotfiles#1143 · run the local gate on the head merged into its base's tip](https://github.com/codekiln/dotfiles/pull/1143) merge, so the gate always runs on what a merge would land?
	- ## Recommendation
		- `merge`. A fix on `main` reaches every open pull request's next check without anyone touching the branch, and the gate judges the tree a squash merge would produce. GitHub's own `pull_request` CI tests the same merge, so this follows the standard. The cost is one full gate run, about ten minutes in the dotfiles, per pull request after each push to `main`.
	- ## Options
		- ### Run the gate on the head merged into the base's tip
			- The check asks GitHub for the base branch's tip, checks it out in the scratch worktree, merges the head into it, and runs the gate there. A head that conflicts runs no gate and gets an item to merge or rebase. A cached pass is keyed by base commit and head commit, so it is redone after the base moves.
			- What an agent sees, on a head that predates a fix: the gate passes with `main`'s fixed test, and the replaced test never runs. Tested in `test/check-pr-ready.sh`, "a head that predates the base's fix runs the base's fixed gate".
			- Cost: a full gate run per pull request after each push to `main`.
			- Reply `merge`.
		- ### Refuse a head that is behind its base
			- The check runs no gate on a head that lacks the base's tip, and lists an item: merge or rebase onto the base.
			- What an agent sees: every push to `main` sends each open pull request back to its agent for a rebase before it can be ready, including heads whose changes don't touch what moved.
			- Cost: the same gate reruns after the rebase, plus a rebase chore and a push for every pull request.
			- Reply `refuse`.
		- ### Leave the gate on the head as it stands
			- Nothing changes. A stale head keeps running tests `main` has replaced, including any future live-kill test.
			- Reply `keep`.
	- ## Evidence
		- The change: [openspec/changes/gate-what-would-land](https://github.com/codekiln/dotfiles/tree/ghi-1140-pr-ready-stale-head/openspec/changes/gate-what-would-land) on the pull request's branch, with its design and the spec scenarios "A head that predates a fix on its base", "The base moves after a pass" and "A head that doesn't merge into its base's tip".
		- The code: `run_gate` in [chezmoi/dot_local/bin/executable_check-pr-ready](https://github.com/codekiln/dotfiles/blob/ghi-1140-pr-ready-stale-head/chezmoi/dot_local/bin/executable_check-pr-ready).
		- GitHub runs a `pull_request` workflow on `refs/pull/<n>/merge`, the head merged into the base: [GitHub docs, events that trigger workflows](https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows#pull_request).
	- ## My Decision
		- **Choice:**
		- **Reason:**
	- ## Outcome
		- Superseded on 2026-12-28 before codekiln decided. codekiln narrowed which changes to check-pr-ready need their decision, and [[check-pr-ready/Decision/Need-codekiln-Only-for-a-Deleted-Test-Case-or-Requirement]] asks that call instead. Under it, [codekiln/dotfiles#1143 · check the head merged into its base's tip](https://github.com/codekiln/dotfiles/pull/1143) deletes no test case and removes no requirement, so it goes through ordinary review.
