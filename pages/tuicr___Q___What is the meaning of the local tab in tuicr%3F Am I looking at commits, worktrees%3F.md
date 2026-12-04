logseq-entity:: [[Logseq/Entity/Question]]

- # What is the meaning of the local tab in [[tuicr]]? Am I looking at commits, worktrees?
	- ## [[AI Answer]]
		- **Short answer:** commits. The Local tab lists the recent commits on the branch you launched tuicr from, newest first. Above them sit two rows for that checkout's uncommitted work, "Unstaged changes" and "Staged changes". It does not list other git worktrees.
		- **Where it sits.** The review target selector has three tabs: Local, Pull Requests and Sessions. `Tab` / `Shift-Tab` switches between them, and opening the selector lands on Local (`TargetTab` in `src/app/mod.rs`; `docs/KEYBINDINGS.md`, "Commit selection / review target selector").
		- **Where the commits come from.** tuicr runs a plain `git log --skip=N --max-count=N` in the repo root, so the list is the history of `HEAD`, the checked-out branch. Commits that are branch tips carry the branch name (`get_recent_commits` in `src/vcs/git/cli.rs`). The selector header shows `git:<branch>` on this tab (`src/ui/selector.rs`).
		- **What the two top rows are.**
			- They are the working tree of the checkout you are in: unstaged edits and the index. The source calls them "worktree rows" (`worktree_row_status`, `src/app/commits.rs`), meaning the working tree, not `git worktree`.
			- In a Git repo both rows always show. A side with nothing in it is dimmed and marked "(no changes)", and the cursor starts on the first row that has something to review (`docs/KEYBINDINGS.md`).
		- **Picking a target.** `Space` toggles commits into a range, and `Enter` opens the review of that range, or of the row under the cursor (`docs/KEYBINDINGS.md`).
		- **Other worktrees.** tuicr reviews only the checkout it was started in. To review a branch checked out in another worktree, start tuicr from that worktree's directory.
		- Source: local clone `github.com/agavra/tuicr` at commit `1d23fd7` (v0.30.0 plus 23 commits); the installed tuicr is 0.30.0, which already has the Local tab.
