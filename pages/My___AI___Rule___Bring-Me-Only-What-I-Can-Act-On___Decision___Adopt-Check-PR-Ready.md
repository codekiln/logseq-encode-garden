logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-22 09:20 EST
asked-by:: `test-pane-env-leak` in [[Claude Code]]
date:: [[2026-12-22 Tue]]

- # Adopt `check-pr-ready` as the bar every pull request clears before an agent names it to me?
- ## Why it's mine
	- `test-pane-env-leak`, a dotfiles worker under `dot-manager`, asks. The change sets the bar for every pull request any agent brings me, and the check itself refuses to call a change to its own bar ready: only you can approve a bar.
- ## Situation
	- On 2026-12-22 you asked for this: "across all my repos, by default, don't ask for my review until the ci is green, all discussion threads have been addressed, and the repo's PR conventions have been met."
	- `check-pr-ready <pr>` checks four things and prints `READY` only when all hold:
		- **(a) gate:** every CI check on the head finished and passed, and at least one ran. A repository without CI declares a `local_gate`, which the check runs against the head.
		- **(b) discussion:** every review thread is resolved, and the last plain comment has a reply or a push after it.
		- **(c) mergeable:** no conflict, not a draft.
		- **(d) conventions:** the title passes `check-pr-title`, plus any title pattern, description pattern or labels the repository declares.
	- Every agent is told to run it: your global rule, and the `hand-codekiln-a-command` and `bring-codekiln-a-decision` skills. `tmux:hand-command` runs it itself and won't type a `gh pr merge` it fails.
- ## Complication
	- You called the first version "a foot gun. Agents really like to give excuses about why they've been lazy." It had four ways out, now closed:
		- **An agent could exempt itself.** A `skip_title_check` key took a reason the agent wrote. Now: no exemption key exists, an unknown key stops the check, and the command takes no reason, waiver or override (`--reason` or `--waive` exits 2).
		- **A pull request could lower its own bar.** The repository's settings were read from the pull request's head. Now: they're read from the base branch, and a pull request that changes the settings, the check, the title check, their tests or the rule page is never ready. It comes to you only as a decision like this one.
		- **No CI counted as green.** A head with zero checks passed (a). Now: zero checks fails unless the base branch declares a local gate.
		- **The output read as a report an agent could narrate past.** Now it's a to-do list (below).
	- The dotfiles have no CI, so they need a local gate. This pull request declares one, `lefthook run pre-commit --all-files`: the hooks a commit runs, over every file. That matches your rule for the dotfiles, that a change may land when its hooks pass. Until you merge it, no dotfiles pull request can pass (a).
	- **The gate, run on this pull request's own head (`8c762918`) today: 91 of 99 hooks passed and 8 failed, in 15 minutes.** None of the eight touch a file this pull request changes:
		- `agents-upkeep`, `agents-wake`, `ai-config-provenance`, `nvim-copilot-one-server`, `nvim-recover-unsaved`: macOS failures that `ghi-902` says [codekiln/dotfiles#907 run every test at commit and fix its macOS failures](https://github.com/codekiln/dotfiles/pull/907) fixes.
		- `nvim-lsp-on-use` and `nvim-messages-never-wait`: "Neovim did not start" in a test's tmux pane. This may be the pane-environment leak [codekiln/dotfiles#923 Tests' tmux panes drop the sandbox's environment](https://github.com/codekiln/dotfiles/issues/923) fixes; I haven't verified it.
		- `nvim-dictate`: "no text arrived". Not yet traced.
	- So adopting the gate means **no dotfiles pull request can be named to you until all eight pass**, [codekiln/dotfiles#907 run every test at commit and fix its macOS failures](https://github.com/codekiln/dotfiles/pull/907) included, since its head still fails the three not in its scope.
	- Those eight failures are agent work, not yours: `ghi-902` is checking which ones its pull request fixes and tracing the rest. Once the suite is green on `main`, the "blocks every pull request" cost goes away; this page asks only whether this is the right bar.
- ## Question
	- Merge [codekiln/dotfiles#1003 check-pr-ready before naming a PR to codekiln](https://github.com/codekiln/dotfiles/pull/1003) and [codekiln/logseq-encode-garden#970 bring codekiln only a pull request that is ready](https://github.com/codekiln/logseq-encode-garden/pull/970), making this the bar?
- ## Recommendation
	- **merge.** It's the bar you asked for, and every exit you named is closed and covered by a test. The dotfiles gate is honest: today it says the suite is red on macOS, which is true. The eight failures become to-dos for the workers who own them, `ghi-902` and me, and no dotfiles pull request reaches you until they're fixed.
- ## Options
	- **Merge both.** The bar holds in every repository from the next `chezmoi apply`. Cost: about 15 minutes the first time a dotfiles pull request is checked, then instant for the same head. Pull requests that are open now, such as [codekiln/dotfiles#907 run every test at commit and fix its macOS failures](https://github.com/codekiln/dotfiles/pull/907), must pass it before an agent names them to you again. Reply `merge`.
	- **Merge, but gate the dotfiles on only the hooks a pull request's own files fire** (`lefthook run pre-commit` over the changed files, as a commit does) until the suite is green. Dotfiles pull requests can reach you again sooner, but a change can pass while a test it never fires is broken. Reply `narrow`.
	- **Change something first.** Say what, in your words; I change it and bring this page back. Reply with the change.
	- **Don't adopt it.** I close both pull requests, and agents keep bringing pull requests without a check. Reply `close`.
- ## Evidence
	- What an agent sees when an item fails, from the check run on #1003 itself:
		- ```
		  NOT READY: https://github.com/codekiln/dotfiles/pull/1003
		  Do not name this pull request to codekiln, and do not explain any item below away.
		  Fix each one, then run check-pr-ready again:
		    - [ ] the bar: this pull request changes the readiness bar (.github/pr-ready.json, chezmoi/dot_local/bin/executable_check-pr-ready, test/check-pr-ready.sh). It is never named to codekiln as ready: bring it only as a Human Decision about changing the bar
		    - [ ] (a) gate: no CI check ran on the head, and the base branch declares no local_gate. Add CI, or have codekiln merge a local_gate into .github/pr-ready.json on the base branch
		  Only codekiln can waive an item, in their own words. Rule: https://codekiln.github.io/logseq-encode-garden/#/page/My%2FAI%2FRule%2FBring-Me-Only-What-I-Can-Act-On
		  ```
	- [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]] is the rule, with a "No explaining a failure away" section.
	- `test/check-pr-ready.sh` in the dotfiles has 21 cases, including each way out above. Every hook passed on each commit.
	- Design and options weighed: `openspec/changes/archive/2026-12-22-close-pr-ready-escapes/design.md` in the dotfiles.
- ## My Decision
	- **Choice:**
	- **Reason:**
- ## Outcome
	-
