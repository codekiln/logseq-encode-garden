logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-28 17:58 EST
asked-by:: `ghi-1140-pr-ready-stale-head`, for `dot-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Check-the-Head-Merged-Into-Its-Base")`
date:: [[2026-12-28 Mon]]
see-also:: [[check-pr-ready]], [[check-pr-ready/Decision/Need-codekiln-Only-for-a-Deleted-Test-Case-or-Requirement]], [[check-pr-ready/Explanation/How-a-Pull-Request-Reaches-codekiln]], [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]], [[lefthook]]

- # Should check-pr-ready run its declared command on the pull request merged into its base, and should that command's key be named command_when_no_ci?
	- ## Situation
		- Since 2026-12-22, two OOM kills on this Omarchy laptop came from a test run by [[check-pr-ready]], and the journal shows no other OOM kill in that time: 2026-12-22 at 20:32 and 2026-12-28 at 13:29. Each raised Omarchy's out-of-memory notice and left a capture in `~/.cache/oom-evidence`. [codekiln/dotfiles#1129 · Test OOM kills are still captured after #1071](https://github.com/codekiln/dotfiles/issues/1129) traced both.
			- What it is: `~/.cache/oom-evidence`, exists on this laptop: the folder where the [memory:capture task](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/mise/tasks/memory/executable_capture) writes the machine's memory state at each OOM kill or memory-pressure crossing.
		- When a repository has no CI, [[check-pr-ready]] runs the command its base branch's `.github/pr-ready.json` declares. The dotfiles declare the pre-commit hooks over every file:
			- ~~~json
			  {"local_gate": "lefthook run pre-commit --all-files"}
			  ~~~
			- What it is: [check-pr-ready](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/bin/executable_check-pr-ready), exists on `main`, installed as `~/.local/bin/check-pr-ready`: the Python program an agent runs before naming a pull request to codekiln. It prints `READY` or a to-do list.
			- What it is: [.github/pr-ready.json](https://github.com/codekiln/dotfiles/blob/main/.github/pr-ready.json), exists on `main`: this repository's list of extra requirements check-pr-ready enforces. Today it has one key, `local_gate`, the command run when a repository has no CI (`lefthook run pre-commit --all-files`); [codekiln/dotfiles#1143 · check the head merged into its base's tip](https://github.com/codekiln/dotfiles/pull/1143) renames that key `command_when_no_ci`.
		- Today the check runs that command in a scratch worktree checked out at the pull request's head, as it stands.
	- ## Complication
		- A head that branched before a fix on `main` still holds the code the fix replaced. Both kills came from a head older than [codekiln/dotfiles#1071 · run live-kill tests through memtest](https://github.com/codekiln/dotfiles/pull/1071): its copy of `test/tmux-scope-memoryhigh-pressure.sh` killed a real process outside `test/lib/memtest.sh`. [codekiln/dotfiles#1140 · check-pr-ready runs its checks on a stale head](https://github.com/codekiln/dotfiles/issues/1140) names the class: a check of a pull request runs code its base branch has already replaced.
			- What it is: [test/tmux-scope-memoryhigh-pressure.sh](https://github.com/codekiln/dotfiles/blob/main/test/tmux-scope-memoryhigh-pressure.sh), exists on `main`: a test that drives a process past its memory limit on purpose, to show how the tmux scopes' memory settings behave.
			- What it is: [test/lib/memtest.sh](https://github.com/codekiln/dotfiles/blob/main/test/lib/memtest.sh), exists on `main`: the helper that runs such a test in a throwaway memory-capped scope, so its kill stays out of the journal and raises no notice.
		- codekiln called the key `local_gate` "nether specific nor descriptive", so the same pull request renames it.
		- What makes it codekiln's: the pull request rewords existing test cases in `test/check-pr-ready.sh`, the ones whose expected text named the old key and the old wording, and rewrites the fixture they run against. Under [[check-pr-ready/Decision/Need-codekiln-Only-for-a-Deleted-Test-Case-or-Requirement]], that needs codekiln's decision. `check-pr-bar 1143`, as [codekiln/dotfiles#1156 · only a deleted test case needs codekiln](https://github.com/codekiln/dotfiles/pull/1156) builds it, prints:
			- ~~~
			  It needs codekiln's decision, because it:
			    - deletes or changes the test case `expect "zero checks and no local gate is not green" 1 "no CI check ran on the head, and the base branch declares no local_gate"` in test/check-pr-ready.sh
			    - deletes or changes the test case `expect "zero checks with a passing local gate on the head passes" 0 "READY"` in test/check-pr-ready.sh
			    - deletes or changes the test case `expect "zero checks with a failing local gate on the head is a to-do" 1 "the local gate \`sh gate.sh\` failed on the head"` in test/check-pr-ready.sh
			    - deletes or changes the test case `CHECK_ARGS="7 --waive gate" expect "a waiver on the command line is refused" 2 "It takes no reason, waiver or override"` in test/check-pr-ready.sh
			    - removes or changes the line `printf 'exit 0\n' >"$clone/gate.sh"` in test/check-pr-ready.sh: it writes a file in the test repository the cases run against, which changes what those cases test
			    - removes or changes the line `git -C "$clone" add gate.sh` in test/check-pr-ready.sh: it changes which files the test repository's commits hold, which changes what the cases test
			    - removes or changes the line `printf 'echo the gate failed; exit 1\n' >"$clone/gate.sh"` in test/check-pr-ready.sh: it writes a file in the test repository the cases run against, which changes what those cases test
			  ~~~
			- What it is: [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh), exists on `main`: check-pr-ready's test suite. It runs the check against a stub `gh`, with 20 `expect` cases saying which pull requests pass and which get a to-do list.
			- What it is: [check-pr-bar](https://github.com/codekiln/dotfiles/blob/ghi-1154-bar-tightens-merges/chezmoi/dot_local/bin/executable_check-pr-bar), proposed in [codekiln/dotfiles#1156 · only a deleted test case needs codekiln](https://github.com/codekiln/dotfiles/pull/1156), not on `main` yet: compares `test/check-pr-ready.sh` and `.github/pr-ready.json` where a pull request branched with its head, and says whether the pull request needs codekiln's decision, goes through ordinary review, or goes back to its author. check-pr-ready runs it.
		- Each reworded case still asserts the same exit code and the same behavior; only the key's name and the words in its message changed. The fixture is the same script, renamed from `gate.sh` to `check.sh`.
			- What it is: `gate.sh` and `check.sh` exist only inside the scratch repository `test/check-pr-ready.sh` builds: a one-line script that exits 0 or 1, standing in for the declared command.
		- Renaming the key in `.github/pr-ready.json` would read as a removed requirement, `local_gate`, if `check-pr-bar` compared keys alone. The requirement is unchanged: the same command, under its new name. `renamed-keys.json` lists the rename, and `check-pr-bar` counts a value moved unchanged to its new name as no removal, so the output above doesn't list it. `test/check-pr-bar.sh` holds that case, "a key renamed per renamed-keys.json, value unchanged, goes through ordinary review", and a value changed in the rename is still reported.
			- What it is: [renamed-keys.json](https://github.com/codekiln/dotfiles/blob/ghi-1154-bar-tightens-merges/chezmoi/dot_local/share/check-pr-ready/renamed-keys.json), proposed in [codekiln/dotfiles#1156 · only a deleted test case needs codekiln](https://github.com/codekiln/dotfiles/pull/1156) and [codekiln/dotfiles#1143 · check the head merged into its base's tip](https://github.com/codekiln/dotfiles/pull/1143), installed under `~/.local/share/check-pr-ready/`: maps each old key name of `.github/pr-ready.json` to its new one. It holds one entry, `local_gate` to `command_when_no_ci`.
			- What it is: [test/check-pr-bar.sh](https://github.com/codekiln/dotfiles/blob/ghi-1154-bar-tightens-merges/test/check-pr-bar.sh), proposed in [codekiln/dotfiles#1156 · only a deleted test case needs codekiln](https://github.com/codekiln/dotfiles/pull/1156): check-pr-bar's test suite, run against a stub `gh` serving fixture files.
	- ## Question
		- May [codekiln/dotfiles#1143 · check the head merged into its base's tip](https://github.com/codekiln/dotfiles/pull/1143) merge, so the declared command always runs on what a merge would land, under the key `command_when_no_ci`?
	- ## Recommendation
		- `merge`. A fix on `main` reaches every open pull request's next check without anyone touching the branch, and the command judges the tree a squash merge would produce. GitHub's own `pull_request` CI tests the same merge, so this follows the standard. The cost is one full run of the pre-commit hooks, about ten minutes in the dotfiles, per pull request after each push to `main`.
		- The name `command_when_no_ci` says what the key holds, one shell command, and when the check runs it, only when no CI check ran on the head. A base branch that still declares `local_gate` keeps working, with a notice to rename it, because a repository on codekiln's work computer may declare it.
		- It merges after [codekiln/dotfiles#1156](https://github.com/codekiln/dotfiles/pull/1156), whose check prints the list above, and after the fix for [codekiln/dotfiles#1139 · Cursor trust test fails on every PR](https://github.com/codekiln/dotfiles/issues/1139) lands and the pre-commit hooks pass on it; `merge` waives nothing.
	- ## Options
		- ### Run the command on the head merged into the base's tip, under command_when_no_ci
			- The check asks GitHub for the base branch's tip, checks it out in the scratch worktree, merges the head into it, and runs the command there. A head that conflicts runs no command and gets an item to merge or rebase. A cached pass is keyed by base commit and head commit, so it is redone after the base gets a new commit.
			- What an agent sees, on a head that predates a fix: the command passes with `main`'s fixed test, and the replaced test never runs. Tested in `test/check-pr-ready.sh`: "a head that predates the base's fix runs the base's fixed check script".
			- Reply `merge`.
		- ### Refuse a head that is behind its base
			- The check runs no command on a head that lacks the base's tip, and lists an item: merge or rebase onto the base.
			- What an agent sees: every push to `main` sends each open pull request back to its agent for a rebase before it can be ready, including heads whose changes don't touch what changed on `main`.
			- Cost: the same run after the rebase, plus a rebase and a push for every pull request.
			- Reply `refuse`.
		- ### Leave the command on the head as it stands, and the key as it is
			- Nothing changes. A stale head keeps running tests `main` has replaced, including any future live-kill test.
			- Reply `keep`.
	- ## Evidence
		- The change: [openspec/changes/check-what-would-land](https://github.com/codekiln/dotfiles/tree/ghi-1140-pr-ready-stale-head/openspec/changes/check-what-would-land) on the pull request's branch, with its design and the spec scenarios "A head that predates a fix on its base", "The base gets a new commit after a pass", "A head that doesn't merge into its base's tip" and "A base that still declares the old key".
		- The code: `run_declared_command` in [chezmoi/dot_local/bin/executable_check-pr-ready](https://github.com/codekiln/dotfiles/blob/ghi-1140-pr-ready-stale-head/chezmoi/dot_local/bin/executable_check-pr-ready), and [renamed-keys.json](https://github.com/codekiln/dotfiles/blob/ghi-1140-pr-ready-stale-head/chezmoi/dot_local/share/check-pr-ready/renamed-keys.json).
			- What it is: `run_declared_command`, proposed in [codekiln/dotfiles#1143 · check the head merged into its base's tip](https://github.com/codekiln/dotfiles/pull/1143), in [check-pr-ready on that branch](https://github.com/codekiln/dotfiles/blob/ghi-1140-pr-ready-stale-head/chezmoi/dot_local/bin/executable_check-pr-ready): the function that checks out the base's tip, merges the head into it, and runs the declared command.
		- GitHub runs a `pull_request` workflow on `refs/pull/<n>/merge`, the head merged into the base: [GitHub docs, events that trigger workflows](https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows#pull_request).
	- ## My Decision
		- **Choice:**
		- **Reason:**
	- ## Outcome
		-
