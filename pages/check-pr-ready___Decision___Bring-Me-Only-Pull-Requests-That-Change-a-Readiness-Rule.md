logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: decided
datetime-last-updated-by-ai:: 2026-12-29 19:55 EST
asked-by:: `ghi-1140-pr-ready-stale-head`, for `dot-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Bring-Me-Only-Pull-Requests-That-Change-a-Readiness-Rule")`
date:: [[2026-12-28 Mon]]
see-also:: [[check-pr-ready]], [[check-pr-ready/Decision/Test-a-Pull-Request-as-main-Would-Look-After-the-Merge]], [[check-pr-ready/Explanation/How-a-Pull-Request-Reaches-codekiln]], [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]], [[My/AI/Rule/Rules-Start-Dynamic-and-Latch-Static]]

- # Should my agents bring me only a pull request that removes or changes a readiness rule or a setting, and merge the rest themselves?
	- ## Situation
		- My agents kept asking me to review pull requests that weren't ready, so my dotfiles now install [check-pr-ready](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/bin/executable_check-pr-ready). An agent runs check-pr-ready before it asks me to look at a pull request, and check-pr-ready prints `READY` or a to-do list for the agent.
		- A readiness rule is one line of my standard for a ready pull request, written as a test in [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh), such as "an unresolved review thread is a to-do". [[check-pr-ready]] explains them in full. My pre-commit hooks run every readiness rule.
		- Each repository can also hold settings for check-pr-ready in a file, [.github/pr-ready.json](https://github.com/codekiln/dotfiles/blob/main/.github/pr-ready.json). My dotfiles have one setting: the command check-pr-ready runs to test a pull request when the repository has no CI, named `local_gate`.
		- On 2026-12-22 my agent wrote check-pr-ready in [PR 1003 · check-pr-ready before naming a pull request to codekiln](https://github.com/codekiln/dotfiles/pull/1003). To stop an agent from weakening check-pr-ready, my agent made check-pr-ready refuse `READY` to any pull request that changes check-pr-ready's code, its readiness rules, .github/pr-ready.json, check-pr-title (the program that checks a pull request's title) or my rule page [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]]. An agent has to bring me every such pull request. One readiness rule makes sure check-pr-ready keeps doing that.
	- ## Complication
		- On 2026-12-25, [PR 1049 · an agent-signed comment is not codekiln's](https://github.com/codekiln/dotfiles/pull/1049) only added readiness rules, and it still came to me.
		- On 2026-12-28, [PR 1143 · run command_when_no_ci on the branch merged with main](https://github.com/codekiln/dotfiles/pull/1143) first only made check-pr-ready stricter, and it still came to me. Later that day my agent changed #1143 to reword readiness rules, so #1143 now has its own Decision page, [[check-pr-ready/Decision/Test-a-Pull-Request-as-main-Would-Look-After-the-Merge]].
		- Neither pull request made check-pr-ready easier to pass. So on 2026-12-28 I asked my agents to bring me only a pull request that removes or changes a readiness rule or a setting, and to merge every other pull request themselves, including a change to check-pr-ready's code.
		- I also asked for a program, not an agent's judgment, to decide which pull requests come to me. [PR 1156 · only a readiness edit goes to codekiln](https://github.com/codekiln/dotfiles/pull/1156) adds that program, [find-readiness-edits](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/bin/executable_find-readiness-edits), which lists every readiness rule and setting a pull request removes or changes.
		- Here is why a change to check-pr-ready's code is safe to merge without me. If an agent changed check-pr-ready to stop listing unresolved review comments, the readiness rule that checks for unresolved review comments would fail, and my pre-commit hooks would stop the commit. To get past my pre-commit hooks, the agent would have to change or remove that readiness rule, and find-readiness-edits would then send the pull request to me.
		- My agent brings #1156 to me for two reasons: I haven't seen how find-readiness-edits works, and #1156 removes the readiness rule from #1003 that makes check-pr-ready send me every pull request that changes check-pr-ready's code, its readiness rules or its settings.
	- ## Question
		- Should my agent merge #1156, so that only a pull request that removes or changes a readiness rule or a setting comes to me?
	- ## Recommendation
		- `approve`. #1049 and the first version of #1143 came to me without weakening anything. find-readiness-edits finds nothing in #1049 or in that first version of #1143 to bring me. find-readiness-edits does send #1156 to me, because #1156 removes a readiness rule.
		- find-readiness-edits compares test/check-pr-ready.sh and .github/pr-ready.json on the pull request's branch with the same files on `main` at the point where my agent started the branch. I can check find-readiness-edits' answer by reading the two versions side by side.
		- If I approve both, my agent merges #1156 first and then #1143. Both add renamed-keys.json, so my agent resolves that overlap when it merges #1143.
	- ## Options
		- ### Bring me only a pull request that removes or changes a readiness rule or a setting
			- My agent merges #1156, then [garden PR 1034 · only a readiness edit goes to codekiln](https://github.com/codekiln/logseq-encode-garden/pull/1034), which updates [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]], the flowchart on [[check-pr-ready/Explanation/How-a-Pull-Request-Reaches-codekiln]] and [[check-pr-ready]] to match.
			- Cost: an agent could weaken check-pr-ready in a way no readiness rule catches, and merge that change without me. When I find such a weakness, I add a readiness rule that catches it.
			- Cost: an agent can reword [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]] or change check-pr-title without me, because find-readiness-edits reads only test/check-pr-ready.sh and .github/pr-ready.json.
			- Cost: in two narrow cases, deleting a line that only sets up a readiness rule and renaming a setting, my agent's own judgment, recorded in a file, decides whether the pull request comes to me.
			- Reply `approve`.
		- ### Keep bringing me every pull request that changes check-pr-ready's files
			- Every later change to check-pr-ready's code, every new readiness rule and every reworded line on [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]] comes to me on a Decision page. My agent closes #1156 and garden PR 1034 without merging them.
			- Reply `keep`.
	- ## Evidence
		- Each `expect` line below calls a shell function that [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh#L67) defines itself, not the Unix tool of that name. The function's three arguments are the readiness rule's name, the exit code the rule wants, and the text check-pr-ready's output must contain.
		- What find-readiness-edits prints for #1156:
			- ~~~
			  It makes a readiness edit, so it goes to codekiln on a Human Decision page. It:
			    - deletes or changes the readiness rule `expect "a pull request that changes $path is never ready" 1 "changes the readiness bar ($path)" "Human Decision"` in test/check-pr-ready.sh
			  ~~~
		- find-readiness-edits' code: [find-readiness-edits](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/bin/executable_find-readiness-edits). My plan for #1156: [the OpenSpec change find-readiness-edits](https://github.com/codekiln/dotfiles/tree/main/openspec/changes/archive/2026-12-28-find-readiness-edits).
	- ## My Decision
		- **Choice:**
			- > Bring me only a pull request that removes or changes a readiness rule or a setting
		- **Reason:**
				- I think this is a sensible decision, but I really don't like how this implies that it's always valid to make a change to a readiness rule or a setting in order to get my attention. I'm going to be upset if agents abuse this loophole to bring more pull requests to my attention. Over time, we should converge on a steady state. If we don't, I'll need to rethink this.
	- ## Outcome
		- On 2026-12-28 my agent merged #1156 as [commit 86a7ec3a · only a readiness edit goes to codekiln](https://github.com/codekiln/dotfiles/commit/86a7ec3a). check-pr-ready now runs find-readiness-edits, and a pull request comes to me only when it deletes or changes a readiness rule or removes a repository requirement. My agents merge every other pull request once check-pr-ready prints `READY`.
		- [issue 1204 · tend-dotfiles counts the pull requests that reached codekiln as readiness edits](https://github.com/codekiln/dotfiles/issues/1204) adds the count that tells me whether this settles.
		- Whether I would decide the same way again: to fill in once that count has run for a few weeks.
