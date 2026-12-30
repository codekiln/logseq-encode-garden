logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: decided
datetime-last-updated-by-ai:: 2026-12-29 19:55 EST
asked-by:: `ghi-1140-pr-ready-stale-head`, for `dot-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Test-a-Pull-Request-as-main-Would-Look-After-the-Merge")`
date:: [[2026-12-28 Mon]]
see-also:: [[check-pr-ready]], [[check-pr-ready/Decision/Bring-Me-Only-Pull-Requests-That-Change-a-Readiness-Rule]], [[check-pr-ready/Explanation/How-a-Pull-Request-Reaches-codekiln]], [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]], [[lefthook]]

- # When a pull request's branch was made before a fix landed on main, should check-pr-ready test what main would look like after the merge?
	- ## Situation
		- [check-pr-ready](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/bin/executable_check-pr-ready) is a Python program in [[My/Dotfiles]] that [[AI/Agent/Manager]]s can use to determine if a pull request from an [[AI/Worker]] pases certain basic requirements for my attention. 
		- In the case that a repository has no CI, check-pr-ready runs a command the repository declares in [.github/pr-ready.json](https://github.com/codekiln/dotfiles/blob/main/.github/pr-ready.json), a file of extra requirements that check-pr-ready reads from the pull request's base branch. The dotfiles declare one command, the [[lefthook]] pre-commit hooks over every file, under the key `local_gate`:
			- ~~~json
			  {
					"local_gate": "lefthook run pre-commit --all-files"
				}
			  ~~~
		- Right now, check-pr-ready runs my pre-commit hooks on the pull request's branch as it is, so the hooks run without any fix that reached `main` after my agent made the branch.
	- ## Complication
		- My pre-commit hooks run my tests, and one of those tests uses up memory on purpose. On 2026-12-22, [PR 1071 · stop the memory-overload test from setting off out-of-memory warnings](https://github.com/codekiln/dotfiles/pull/1071) changed that test on `main` so that Omarchy no longer shows me an out-of-memory warning when the test runs. Branches my agents had made before then still held the old copy of the test.
		- Later on 2026-12-22, and again on 2026-12-28, check-pr-ready ran that old copy of the test from a branch made before #1071. Both times, Omarchy showed me an out-of-memory warning for a test, not for a real problem. [issue 1129 · out-of-memory warnings still came from old copies of a test after #1071](https://github.com/codekiln/dotfiles/issues/1129) has the details.
		- The same thing can happen after any fix. When an agent's branch is older than a fix on `main`, check-pr-ready runs the code from before the fix. [issue 1140 · check-pr-ready runs tests on a branch older than main's fixes](https://github.com/codekiln/dotfiles/issues/1140) tracks this general problem.
		- To fix this, [PR 1143 · run command_when_no_ci on the branch merged with main](https://github.com/codekiln/dotfiles/pull/1143) makes check-pr-ready copy the pull request's branch into a temporary folder, merge the newest `main` into that copy, and run my pre-commit hooks there.
		- #1143 also renames `local_gate` to `command_when_no_ci`, because `local_gate` doesn't say what the command is for or when it runs.
		- A readiness rule is one line of my standard for a ready pull request, written as a test in [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh), such as "an unresolved review thread is a to-do". [[check-pr-ready]] explains them in full. I asked my agents to bring me any pull request that changes a readiness rule. #1143 renames `local_gate` to `command_when_no_ci` inside some readiness rules, so my agent brought #1143 to me. While I'm looking at #1143, I'm also deciding whether check-pr-ready should test the branch merged with `main`. The Evidence section shows the reworded readiness rules.
	- ## Question
		- When a pull request's branch was made before a fix landed on `main`, check-pr-ready today runs my pre-commit hooks on the branch as it is, without that fix. Should check-pr-ready instead run them on what `main` would look like after the merge?
	- ## Recommendation
		- `approve`. check-pr-ready will then run my pre-commit hooks on each open pull request's code combined with the newest `main`, so every fix on `main` is included. An agent has to update its branch only when the branch conflicts with `main`. In my repositories that have CI, GitHub already tests a pull request merged with the newest `main`. With this change, my repositories without CI will test a pull request the same way. The cost is one more run of my pre-commit hooks, about ten minutes, for each open pull request each time `main` changes.
	- ## Options
		- ### Test what main would look like after the merge
			- check-pr-ready runs my pre-commit hooks on the pull request's code plus every fix on `main`, even when the pull request's branch was made before the fix. When a pull request's branch conflicts with `main`, check-pr-ready gives the agent a to-do item: update the branch first. The setting in .github/pr-ready.json is renamed from `local_gate` to `command_when_no_ci`.
			- Reply `approve`, and my agent merges #1143.
		- ### Make agents update their branch whenever main changes
			- Whenever `main` changes, check-pr-ready reports every open pull request as not ready until its agent updates the branch, even when the pull request doesn't touch what changed on `main`. The setting in .github/pr-ready.json is renamed from `local_gate` to `command_when_no_ci`.
			- Reply `require-update`, and my agent changes #1143 to do this instead, then merges it.
		- ### Keep testing the branch as it is
			- check-pr-ready keeps running my pre-commit hooks on a branch without the fixes that reached `main` after the branch was made, as it did when an old copy of the test that uses up memory set off out-of-memory warnings on 2026-12-22 and 2026-12-28. The setting in .github/pr-ready.json keeps the name `local_gate`.
			- Reply `keep`, and my agent closes #1143.
	- ## Evidence
		- Each `expect` line below calls a shell function that [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh#L67) defines itself, not the Unix tool of that name. The function's three arguments are the readiness rule's name, the exit code the rule wants, and the text check-pr-ready's output must contain.
		- The readiness rules #1143 rewords, each old line followed by its new line:
			- ~~~diff
			  -expect "zero checks and no local gate is not green" 1 "no CI check ran on the head, and the base branch declares no local_gate"
			  +expect "zero checks and no command_when_no_ci is not green" 1 "declares no command_when_no_ci"
			  -expect "zero checks with a passing local gate on the head passes" 0 "READY"
			  +expect "zero checks with a passing command_when_no_ci on the head passes" 0 "READY"
			  -expect "zero checks with a failing local gate on the head is a to-do" 1 "the local gate \`sh gate.sh\` failed on the head"
			  +expect "zero checks with a failing command_when_no_ci on the head is a to-do" 1 "\`sh check.sh\`, declared under command_when_no_ci, failed on the head"
			  -CHECK_ARGS="7 --waive gate" expect "a waiver on the command line is refused" 2 "It takes no reason, waiver or override"
			  +CHECK_ARGS="7 --waive checks" expect "a waiver on the command line is refused" 2 "It takes no reason, waiver or override"
			  ~~~
		- #1143 rewords the message check-pr-ready prints when a repository's .github/pr-ready.json declares no `command_when_no_ci`. That readiness rule now looks for a few words of the new message, and still checks that check-pr-ready reports the pull request as not ready. In the readiness rule where check-pr-ready refuses `--waive`, the example word changes from `gate` to `checks`. In the readiness rule where the command fails, the expected message now names `command_when_no_ci`. The readiness rule where the command passes changes only its name.
		- [PR 1156 · only a readiness edit goes to codekiln](https://github.com/codekiln/dotfiles/pull/1156) adds a program, find-readiness-edits, that lists every readiness rule a pull request changes. On 2026-12-28 my agent ran find-readiness-edits on #1143. find-readiness-edits listed the four readiness rules above, and three setup lines that rename `gate.sh`, the script the pretend pull request's command runs, to `check.sh`. Before merging #1143, my agent runs find-readiness-edits again, and brings #1143 back to me if it lists anything more.
		- To see every file #1143 changes: [#1143's changes](https://github.com/codekiln/dotfiles/pull/1143/files). My plan for #1143, which explains why it merges `main` into a copy instead of asking agents to update their branches: [check-what-would-land · run the command on what would land](https://github.com/codekiln/dotfiles/tree/main/openspec/changes/archive/2026-12-28-check-what-would-land).
		- GitHub's documentation on testing a pull request merged with the branch it merges into: [events that trigger workflows, pull_request](https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows#pull_request).
		- GitLab's documentation on the same idea, which GitLab calls merged results pipelines: [merged results pipelines](https://docs.gitlab.com/ci/pipelines/merged_results_pipelines/).
	- ## My Decision
		- **Choice:**
			- let's go with the option in "Test what main would look like after the merge"
		- **Reason:**
			- while updating branches by merging the target branch into the merge branch makes sense, requiring that it be done for every commit and every pr is likely to cause significant churn. 
			- in gitlab, I used to have an option for showing CI test results based on a simulation of merging the destination branch (usually the default branch) into the MR branch. That's the scenario that I'm used to and would like to continue using.
	- ## Outcome
		- On 2026-12-29 my agent merged #1143 as [commit 95b7e586 · run command_when_no_ci on the branch merged with main](https://github.com/codekiln/dotfiles/commit/95b7e586), after [PR 1156 · only a readiness edit goes to codekiln](https://github.com/codekiln/dotfiles/pull/1156). check-pr-ready now merges a pull request's branch with the newest `main` in a temporary copy and runs my pre-commit hooks there, and the setting is named `command_when_no_ci`. A repository that still declares `local_gate` keeps working, with a notice to rename it.
		- The first full run of my pre-commit hooks on #1143 merged with `main` failed once in a tmux test that #1143 doesn't touch, and passed on the rerun. [issue 1186 · tmux-ai-lazyvim-zsh-foreground fails under a busy full hook run](https://github.com/codekiln/dotfiles/issues/1186) tracks that test.
		- Whether I would decide the same way again: to fill in once I've seen a few pull requests go through.
