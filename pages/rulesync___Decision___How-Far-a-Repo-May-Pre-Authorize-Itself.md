logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-27 08:55 EST
asked-by:: `repo-pre-authorized-actions`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="How-Far-a-Repo-May-Pre-Authorize-Itself")`
date:: [[2026-12-22 Tue]]

- # How far may a repo pre-authorize its own agents, and which actions may it never grant itself?
	- ## Situation
		- On 2026-12-22, auto mode in a gardens manager refused "sync my gardens", because your request reached it by relay, per [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]].
		- [[rulesync]] already has a harness-neutral permissions file, `.rulesync/permissions.jsonc`, which exists today and which your dotfiles use for your user-level [[Claude/Code/Settings]].
		- The proposal, none of it built yet: a push-to-main repo, meaning one without rigid CI where pushing to `main` is routine, grants itself actions in that file. The first action is `mise run repo:sync`, a global [[mise/Task]] your dotfiles would ship. It waits while you write, commits your finished work by named paths, merges, keeps both sides of a conflict, pushes without force, and reloads open buffers. Gardens adopt it first.
		- Where the grant reaches, as observed with rulesync 52.0.0 on 2026-12-22:
			- [[Claude Code]] gets it: `rulesync generate` writes `Bash(mise run repo:sync)` into the project's `permissions.allow`, which Claude Code applies before auto mode's check.
			- [[Codex/CLI]] is held. Rulesync can't write its rule without also setting an approval policy and a permissions profile for every Codex session in the repo.
			- [[CursorAI]] CLI joins once a check shows it matches the whole command and not every `mise` command.
			- [[GitHub/CoPilot/CLI]] has no repo-scoped setting for shell approvals.
			- A harness without the setting asks you once, in its own pane, for the one command. The task itself reads the repo's file and refuses without a grant in every harness.
	- ## Complication
		- The grant lives in the repo, so whoever edits the repo's file edits what agents may do there without you. A repo you don't watch closely, or an agent editing its own repo, could widen it.
		- A check before commit can hold a limit; it can't hold it at every moment. mise runs a repo's own task in place of a global task of the same name, so a `repo:sync` file written inside a garden would run under the grant until the next commit or `tend-dotfiles` run refuses it.
		- Sync is the first time an agent, asked by relay, decides when your uncommitted work is published. [logseq-encode-garden](https://github.com/codekiln/logseq-encode-garden) is public and published as a site. Your half-written page, a draft, or work you staged in [[Lazygit]] for a different commit could go out under a generic commit message.
		- `repo-pre-authorized-actions`, a Claude Code worker under `dot-manager`, asks while proposing [codekiln/dotfiles#984 ✨ feat(agents): propose letting each repo pre-authorize its routine actions (#983)](https://github.com/codekiln/dotfiles/pull/984), which serves [codekiln/dotfiles#983 Let each repo pre-authorize its own routine actions across every agent harness](https://github.com/codekiln/dotfiles/issues/983).
		- It sets what any agent may do in your name without asking you, from a file inside the repo, including pushing your uncommitted pages to a public garden. That is a trade-off between your attention and your exposure, and only you can weigh it, per [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]].
		- `ghpr-984-adversarial-review`, a second Claude Code worker, reviewed the proposal at your request on 2026-12-22 and revised this page. What it found is under `## Adversarial review` in the design linked under Evidence.
	- ## Question
		- What may a repo's own file grant, which actions may it never grant however it's written, and may sync commit work you haven't committed?
	- ## Recommendation
		- **`menu`**: a repo may grant only tasks from a `repo:` menu of global [[mise/Task]]s that the dotfiles ship and review, and no menu task may cross the floor below. A check refuses any other grant, and a `repo:` task the repo defines for itself.
		- The reason: what each action does is written and reviewed once, in the dotfiles. A repo chooses from the menu. Adding an action costs one dotfiles pull request.
		- The floor, which no `repo:` task may cross:
			- deploy or release anything
			- read or write a credential, such as 1Password, fnox or `gh auth`
			- rewrite history: force-push, rebase a pushed branch, reset
			- push to a branch with required checks
			- send anything in your name outside git: a Slack message, an issue comment, an email
			- run with `sudo`
			- change an agent's permission settings
			- commit a file you have staged, have unsaved in Neovim, or are writing in
		- Sync commits the rest of your uncommitted work, and its output lists each new file it adds. The reason: "sync my gardens" from another machine is of little use if the pages you wrote stay behind, and the last floor line keeps back what you are plainly still working on. A page you saved and walked away from half-written still goes out. If that is too much, add `no-commit`.
	- ## Options
		- **Menu of reviewed global tasks, bounded by the floor.** A repo grants itself only tasks from the dotfiles' `repo:` menu. Narrowest reach, and each action is reviewed once. Costs a dotfiles pull request for each new kind of action, and a repo's one-off chore still asks. Reply `menu`.
		- **Any command or repo task, except the floor.** A repo may grant any command or its own task, and the check refuses only grants that match the floor. Every repo is self-serve. A repo can widen its reach by editing its own task, and a floor written as command patterns misses whatever the patterns don't spell out. Reply `floor`.
		- **No self-grants.** Keep today's rule: every routine action waits for your go in its pane. Nothing new can go wrong, and "sync my gardens" stays blocked whenever it is relayed. Reply `none`.
		- **With `menu` or `floor`, sync without committing.** Sync only merges and pushes commits you already made, and never commits for you. Nothing unfinished is published. Pages you wrote and didn't commit stay on the machine you wrote them on until you commit them. Add `no-commit` to your reply, as in `menu no-commit`.
		- To change the floor itself, add or strike lines under Recommendation and reply with the option word.
	- ## Evidence
		- The proposal's design: [`openspec/changes/repo-pre-authorized-actions/design.md` on the branch](https://github.com/codekiln/dotfiles/blob/983-repo-pre-authorized-actions/openspec/changes/repo-pre-authorized-actions/design.md), with the harness table, the sync steps and the review's findings.
		- The line a garden would carry in `.rulesync/permissions.jsonc`:
			- ```jsonc
			  "permission": { "bash": { "mise run repo:sync": "allow" } }
			  ```
		- What rulesync 52.0.0 wrote for that line in a scratch repo, for Codex, in `.codex/config.toml`, beside the rule itself:
			- ```toml
			  default_permissions = "rulesync"
			  approval_policy = "on-request"
			  approvals_reviewer = "auto_review"
			  ```
		- Your dotfiles already keep this feature away from Codex at user level for the same reason, in [`chezmoi/dot_aiglobal/rulesync.jsonc`](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_aiglobal/rulesync.jsonc): it "always writes a `[permissions.rulesync]` profile and sets `default_permissions` to it, replacing the sandbox Codex runs with".
		- A repo's own task runs in place of a global one: with mise 2026.12.14, a file `mise-tasks/nvim/idle` in a scratch repo ran when `mise run nvim:idle` was called there.
		- Claude Code's limits on the grant, from [its permissions documentation](https://code.claude.com/docs/en/permissions.md): "A rule with no `*` matches one exact command", and a project's allow rules apply "only after you accept the workspace trust dialog". An agent that adds a pipe or a variable to the command is asked again.
		- Copilot CLI's limit, from rulesync's `src/features/permissions/copilotcli-permissions.ts`: "the CLI's `permissions.allow`/`ask`/`deny` rule arrays are accepted only in MDM/enterprise managed settings".
		- Claude Code reads its `autoMode` key only from user and managed settings, so a repo can't steer the classifier. The proposal keeps that boundary and grants one command through `permissions.allow` instead.
		- Your shared library for bringing a change into your checkout already leaves staged work alone: [`chezmoi/dot_config/mise/tasks/logseq/_ship.sh`](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/mise/tasks/logseq/_ship.sh), "Staged work is codekiln's lazygit staging".
		- Refreshed on 2026-12-27 with rulesync 55.0.0, in [[rulesync/Ref/Review-and-Merge-Policy-Across-Harnesses]]: [[CursorAI]] CLI matches `Shell(mise run repo:sync)` as a word prefix of each simple command, so it rejects `mise run repo:other` and a command chained onto sync, and accepts extra arguments after sync. Codex and Copilot CLI are unchanged. The same page lines up push, pull request, comment and merge actions per harness.
		- Your words that started it, relayed by work-manager: "I would like to have an ability to have each garden or actually each repo make it so that it can pre-authorize itself." And: "There's nothing really special about Knowledge Garden repositories, but there are a whole class of repositories that are not like regular source code repositories that have rigid ci."
	- ## My Decision
		- Answer here, on this page: write your option word under Choice and your reason under Reason. The worker that asked has been closed so it isn't holding a window open while it waits. `dot-manager` checks this page before each dotfiles update and starts a worker to carry out your answer.
		- **Choice:**
		- **Reason:**
	- ## Outcome
		-
