logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: decided
datetime-last-updated-by-ai:: 2026-12-28 13:51 EST
asked-by:: `logseq-lazyvim-gap-2`, for `logseq-gardener-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Turn-On-Auto-Merge-for-the-Move-Block-PR")`
date:: [[2026-12-28 Mon]]

- # May the agent turn on GitHub auto-merge for the logseq-gardener pull request that adds `\m`?
	- ## Situation
		- Between 08:00 and 09:50 EST on 2026-12-28, [[Person/codekiln/GitHub/logseq-gardener]]'s `main` took seven merges while [PR #1583 · move a block to another page with \m](https://github.com/codekiln/logseq-gardener/pull/1583) waited, three of them release pull requests that merge on their own. The PR's `build-plugins` check took about 30 minutes on each of its last three heads.
		- The PR adds `\m` and `:Lsg move`, which move a block with its children to another page, and closes [Issue #1546 · Move a block with its children to another page in one step](https://github.com/codekiln/logseq-gardener/issues/1546). `check-pr-ready 1583` printed `READY` at 09:52 EST: every check passed, no review thread is open, and it has no conflict.
	- ## Complication
		- `main`'s branch protection requires a branch to be up to date before it merges (`strict: true`, required checks `title` and `ci`). Each time `build-plugins` finishes, `main` has moved, so the agent merges `main` in and waits another 30 minutes. It has done that five times.
		- [[GitHub/PR/Auto-Merge]] would end the race: GitHub merges the PR itself once the required checks pass on an up-to-date head. Claude Code's auto mode refused `gh pr merge 1583 --squash --auto` as a destructive or unwanted action, so turning it on needs codekiln's go, given in the agent's own pane, per [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]].
	- ## Question
		- May `logseq-lazyvim-gap-2` run `gh pr merge 1583 --squash --auto` on PR #1583?
	- ## Recommendation
		- **`go`**. The PR passes `check-pr-ready`, and auto-merge only merges it once GitHub's required checks pass again on an up-to-date head, so it adds no risk beyond the merge codekiln's priorities already ask agents to make themselves. Without it the PR keeps missing its window.
	- ## Options
		- **Turn on auto-merge for PR #1583 only.** The agent runs the command once, in its pane. GitHub may merge after `title` and `ci` pass but before `build-plugins` finishes on the final head, since only those two are required; `build-plugins` passed on every earlier head of this PR. Reply `go`.
		- **Keep merging `main` in and retrying by hand.** No new permission; it may take several more hours, or never land while releases keep merging. Reply `retry`.
		- **Merge it yourself** with the "Enable auto-merge" or "Update branch" and "Squash and merge" buttons on the PR page. Reply `mine`.
	- ## Evidence
		- [PR #1583 · move a block to another page with \m](https://github.com/codekiln/logseq-gardener/pull/1583), with its checks and description.
		- The command auto mode refused: `gh pr merge 1583 --squash --auto --subject "✨ feat(nvim): move a block to another page with \m (#1546) (#1583)"`
		- Branch protection on `main`: `gh api repos/codekiln/logseq-gardener/branches/main/protection --jq .required_status_checks` printed `{"contexts":["title","ci"],"strict":true}`.
		- The priority that lets agents merge their own pull requests: "Merge without waiting on codekiln" in `.claude/rules/priorities.md` of logseq-gardener.
	- ## My Decision
		- **Choice:**
		- **Reason:**
	- ## Outcome
		- codekiln merged [PR #1583 · feat(nvim): move a block to another page with \m](https://github.com/codekiln/logseq-gardener/pull/1583) by hand at 17:49 UTC on 2026-12-28, without a reply on this page, which matches the `mine` option. The feature shipped in [lsg v0.0.193](https://github.com/codekiln/logseq-gardener/releases/tag/v0.0.193). The branch kept falling behind `main` until then, which is the problem [Issue #1335 · Let ready pull requests merge without falling behind main](https://github.com/codekiln/logseq-gardener/issues/1335) is fixing for every pull request.
