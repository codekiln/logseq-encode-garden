logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[tuicr/Q/What is PR mode in tuicr?]], [[gh-dash/Q/How do I do the equivalent of Merge without waiting for requirements to be met (bypass rules) or use --admin?]]

- # What are the modes of [[tuicr]], and how do I switch between them? What's the fastest way to merge a tuicr PR?
	- Asked [[2026-12-21 Mon]] while reviewing [codekiln/logseq-gardener#1428](https://github.com/codekiln/logseq-gardener/pull/1428) in a tuicr pane that `mise run tuicr:review-tmux` opened on the worker's worktree. tuicr showed the PR's changes, yet a copy command answered that it only applies in PR mode.
	- ## [[AI Answer]]
		- **Short answer:** "PR mode" is one of tuicr's diff sources, not a key mode. `mise run tuicr:review-tmux` opened a local review of the branch's commits, which shows the same changes as the PR but isn't the PR. Switch without quitting: type `:prs`, pick #1428 and press `Enter`. tuicr doesn't merge; from gh-dash press `m` to merge, or `M` for codekiln's confirmed admin merge.
		- **Why the command refused.** The command is `:copy-url`, "Copy the pull request URL (PR mode)" (`src/input/action.rs:416`). It copies the open PR's URL and warns `:copy-url only applies in PR mode` unless the diff source is a pull request (`src/handler.rs:728-731`). `:copy-pr` isn't a command and would answer `Unknown command: copy-pr` (`src/handler.rs:1246`). A local review has no PR attached, so it has no URL to copy.
		- **Two meanings of "mode".**
			- The **diff source** is what is being reviewed: uncommitted changes, a commit range, a piped diff, or a forge pull request (`enum DiffSource`, `src/app/mod.rs:674-691`). "PR mode" means the source is `DiffSource::PullRequest`.
			- The **input mode** is what keys do at the moment, the way Vim has modes: `Normal`, `Comment`, `Command` (after `:`), `Search`, `VisualSelect`, `Help`, `CommitSelect` (the review target selector) and several pickers and confirm dialogs (`enum InputMode`, `src/app/mod.rs:624-656`). No command is limited to one of these; the PR-only refusals all test the diff source.
		- **The diff sources**
			- | Source           | Start it with                   | PR-only commands work? |
			  |------------------|---------------------------------|------------------------|
			  | Commit selector  | `tuicr` (no flags)              | no                     |
			  | Commit range     | `tuicr -r main..HEAD`           | no                     |
			  | Working tree     | `tuicr -w`                      | no                     |
			  | Range + worktree | `tuicr -r main..HEAD -w`        | no                     |
			  | File annotate    | `tuicr --file <path>`           | no                     |
			  | All files        | `tuicr -A`                      | no                     |
			  | Piped diff       | `tuicr --stdin` (diff on stdin) | no                     |
			  | Pull request     | `tuicr pr <n>`                  | yes                    |
			- The flags are from `tuicr --help` (0.31.0). `-r`, `-w` and the selector map to `CommitRange`, `StagedAndUnstaged` and `StagedUnstagedAndCommits` (`src/app/commits.rs:292`, `src/app/commits.rs:1176`, `src/app/diff_load.rs:1403`). `--file` and `-A` open files with no Git backend at all (`src/app/mod.rs:2238-2239`). `--stdin` is a snapshot with nothing to reload (`Piped`, `src/app/mod.rs:688-690`), and it can't be combined with other scope flags (`docs/CLI.md:124`).
			- `tuicr pr` with no target opens the PR for the current branch (`tuicr pr --help`), so running it in the worker's worktree opens #1428 directly. `tuicr mr` is the same command for GitLab.
		- **Commands that work only in PR mode:** `:submit` (`src/app/submit.rs:32`), `:copy-url` (`src/handler.rs:730`), `:comments unresolved|all|hide` (`src/handler.rs:1530`), and `:ready` / `:draft` (`src/app/pr.rs:1612`). Everything else works in every source: comments, `:clip` export, `--stdout`, `:summary`, themes and the rest.
		- **Switching inside a running tuicr.** You don't have to quit. The review target selector has three tabs, Local, Pull Requests and Sessions (`enum TargetTab`, `src/app/mod.rs:893-897`).
			- `:prs` opens the selector on Pull Requests (`src/input/action.rs:461`); `:commits` (alias `:targets`) opens it on Local; `:sessions` opens Sessions. `Tab` / `Shift-Tab` move between tabs, `/` filters loaded PRs, `r` cycles all open PRs and the ones requesting your review, and `Enter` opens the row (`docs/KEYBINDINGS.md:426-458`).
			- Opening a PR saves the local review first, so local comments and reviewed marks are kept, and parks the checkout for the Local tab (`enter_pr_diff_mode`, `src/app/pr.rs:20-64`, the save at line 37). Picking from the Local tab later takes you back.
			- Comments don't follow you across. A local review and a PR review are separate saved sessions; [[tuicr/Q/What is PR mode in tuicr?]] covers carrying comments over by hand with `tuicr review add`.
		- **Fastest way to merge.** tuicr has no merge command: no `:merge` in the command list (`docs/KEYBINDINGS.md:300-360`), and the forge code only reads merged state, to make a merged PR read-only (`read_only_reason`, `src/app/mod.rs:744-752`). In tuicr the most a review does is `:submit approve`. Fastest routes from this setup:
			- **gh-dash:** select the PR and press `m`, gh-dash's built-in merge, which runs `gh pr merge`. `M` runs `mise run gh:dash:merge-admin-confirm`, which asks `Admin-merge <repo>#<n>, bypassing required checks? [y/N]` and then runs `gh pr merge --admin` (`~/.config/gh-dash/config.yml:94-97`). `T` opens the same PR in tuicr already in PR mode (`tuicr pr {{.RepoName}}#{{.PrNumber}}`, line 89).
			- **A shell:** `gh pr merge 1428 --repo codekiln/logseq-gardener --merge --delete-branch`.
			- In codekiln's garden and dotfiles workflow you usually needn't merge at all: the agent that opened the PR merges it itself once the review is done, per [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]] step 5. Leave your review in tuicr and the worker merges.
		- Source: tuicr v0.31.0 source, tag commit `22e389f`, from the GitHub release tarball; also `tuicr --help`, `tuicr pr --help` and `tuicr --version` from the installed 0.31.0.
