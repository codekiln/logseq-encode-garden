logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: decided
datetime-last-updated-by-ai:: 2026-12-28 16:10 EST
asked-by:: `ghi-1335-merge-without-falling-behind`, for `logseq-gardener-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Stop-Requiring-Up-to-Date-Branches-on-Main")`
date:: [[2026-12-28 Mon]]
decided:: [[2026-12-28 Mon]]
see-also:: [[Person/codekiln/GitHub/logseq-gardener]], [[GitHub/Branch-Protection]], [[GitHub/Merge-Queue]], [[lsg/Decision/Turn-On-Auto-Merge-for-the-Move-Block-PR]]

- # Should `main` in logseq-gardener stop requiring pull requests to be up to date before they merge?
- ## Situation
	- The median successful `ci` run on a pull request took 24 minutes, over the last 30 runs (2026-12-27 and 2026-12-28).
	- On 2026-12-28, `main` moved 12 times between 10:22 and 15:45 UTC: 6 `feat` or `fix` merges, each followed 10 to 15 minutes later by its release pull request.
	- [[GitHub/Branch-Protection]] on `main` requires `title` and `ci`, with "Require branches to be up to date before merging" on.
- ## Complication
	- A pull request that starts `ci` is usually behind `main` again before `ci` finishes, so it can't merge until someone merges `main` in and waits for another run. [PR #1583 · move a block to another page with \m](https://github.com/codekiln/logseq-gardener/pull/1583) sat green and ready for hours this way, which led to [[lsg/Decision/Turn-On-Auto-Merge-for-the-Move-Block-PR]]. Each such pull request would need the same workaround.
	- The standard fix, a [[GitHub/Merge-Queue]], isn't available: GitHub offers it only to organization-owned repositories, and codekiln's personal account owns this one.
	- Branch protection is a repository setting codekiln owns, so the call is codekiln's.
- ## Question
	- Turn off "Require branches to be up to date before merging" on `main`, keeping `title` and `ci` required?
- ## Recommendation
	- Turn it off. A pull request then merges as soon as its own checks pass and GitHub reports no conflict, and a release pull request no longer pushes every other pull request behind.
	- The risk is two pull requests that each pass alone and break `main` together. [PR #1605 · open a main-broken issue when CI fails on main](https://github.com/codekiln/logseq-gardener/pull/1605) covers it: CI already runs on every push to `main`, the new Main health workflow opens a `main-broken` issue when it fails and closes it when it passes, the standing priorities give that issue a worker first, and a release pull request must pass `ci` on the newest `main` before it tags, so a broken `main` doesn't ship.
	- The full design is `openspec/changes/merge-without-falling-behind/design.md` in that pull request.
- ## Options
	- **Turn off the up-to-date requirement (recommended).** Ready pull requests merge right away. A rare combined break shows up as a `main-broken` issue within one CI run on `main`, before any release. Undo any time by setting `strict=true` again. Reply: `off`
		- The command, which the agent in tmux window `ghi-1335-merge-without-falling-behind` runs once you reply `off` there, or which you run yourself:
		  ```bash
		  gh api --method PATCH repos/codekiln/logseq-gardener/branches/main/protection/required_status_checks -F strict=false
		  ```
		- Or in the browser: Settings → Branches → `main` → uncheck "Require branches to be up to date before merging" → Save changes.
	- **Move the repository to an organization and turn on a merge queue.** Every pull request is tested on top of `main` before it merges, with no manual updates. The repository's URL, the docs site at `codekiln.github.io/logseq-gardener` and the `mise use github:codekiln/logseq-gardener` install line all change. CI already has `merge_group` triggers. Reply: `org`
	- **Keep the requirement.** `main` never receives a combination of pull requests that wasn't tested together, and ready pull requests keep waiting for manual updates and re-runs. Reply: `keep`
- ## Evidence
	- Current setting: `gh api repos/codekiln/logseq-gardener/branches/main/protection` shows `"strict":true,"contexts":["title","ci"]`.
	- [Issue #1335 · Let ready pull requests merge without falling behind main](https://github.com/codekiln/logseq-gardener/issues/1335) asks for this design.
	- [PR #1336 · merge main into pull requests whose only conflict is a docs journal](https://github.com/codekiln/logseq-gardener/pull/1336) already keeps the daily journal from blocking merges.
	- [GitHub: Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue) says merge queues need an organization-owned repository.
- ## My Decision
	- **Choice:** off
	- **Reason:** codekiln delegated the call to `logseq-gardener-manager`, which took the recommendation because the Main health workflow in [PR #1605 · open a main-broken issue when CI fails on main](https://github.com/codekiln/logseq-gardener/pull/1605) catches a combined break before any release.
- ## Outcome
	- `logseq-gardener-manager` ran the command at about 14:40 EST on 2026-12-28. `gh api repos/codekiln/logseq-gardener/branches/main/protection/required_status_checks` now shows `"strict":false` with `title` and `ci` still required.
	- Before the change, PR #1605 itself passed CI twice and printed READY, and fell behind `main` both times, over six CI runs in about three hours.
