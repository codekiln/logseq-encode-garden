logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
asked-by:: `repo-pre-authorized-actions` in [[Claude Code]]
date:: [[2026-12-22 Tue]]

- # How far may a repo pre-authorize its own agents, and which actions may it never grant itself?
	- ## Why it's mine
		- `repo-pre-authorized-actions`, a Claude Code worker under `dot-manager`, asks while proposing [codekiln/dotfiles#984 ✨ feat(agents): propose letting each repo pre-authorize its routine actions (#983)](https://github.com/codekiln/dotfiles/pull/984), which serves [codekiln/dotfiles#983 Let each repo pre-authorize its own routine actions across every agent harness](https://github.com/codekiln/dotfiles/issues/983).
		- It sets what any agent may do in your name without asking you, in every harness, from a file inside the repo. That is a trade-off between your attention and your exposure, and only you can weigh it, per [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]].
	- ## Situation
		- On 2026-12-22, auto mode in a gardens manager refused "sync my gardens", because your request reached it by relay, per [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]].
		- [[rulesync]] already has a harness-neutral permissions file, `.rulesync/permissions.jsonc`. `rulesync generate` turns it into each harness's project setting: [[Claude/Code/Settings]] `permissions.allow`, a [[Codex/CLI]] `prefix_rule`, and a [[CursorAI]] CLI `Shell(...)` entry. [[GitHub/CoPilot/CLI]] has no repo-scoped setting for shell approvals, so it keeps asking.
		- The proposal: a push-to-main repo, meaning one without rigid CI where pushing to `main` is routine, grants itself actions in that file. The first action is `mise run repo:sync`: commit by named paths, `git pull --no-rebase`, keep both sides of a conflict, plain `git push`, reload open buffers. Gardens adopt it first.
	- ## Complication
		- The grant lives in the repo, so whoever edits the repo's file edits what agents may do there without you. A repo you don't watch closely, or an agent editing its own repo, could widen it.
		- Each harness enforces only what it is told. Only a check that runs before commit holds the same limit in Claude Code, Codex and Cursor alike.
	- ## Question
		- What may a repo's own file grant, and which actions may it never grant, however it's written?
	- ## Recommendation
		- **`menu`**: a repo may grant only tasks from a `repo:` menu of global [[mise/Task]]s that the dotfiles ship and review, and no menu task may cross the floor below. A pre-commit check refuses any other grant.
		- The reason: what each action does is written and reviewed once, in the dotfiles. A repo can choose from the menu but can't widen it by editing its own file or its own task. Adding an action costs one dotfiles pull request.
		- The floor, which no `repo:` task may cross:
			- deploy or release anything
			- read or write a credential, such as 1Password, fnox or `gh auth`
			- rewrite history: force-push, rebase a pushed branch, reset
			- push to a branch with required checks
			- send anything in your name outside git: a Slack message, an issue comment, an email
			- run with `sudo`
			- change an agent's permission settings
	- ## Options
		- **Menu of reviewed global tasks, bounded by the floor.** A repo grants itself only tasks from the dotfiles' `repo:` menu. Narrowest reach, and each action is reviewed once. Costs a dotfiles pull request for each new kind of action, and a repo's one-off chore stays gated. Reply `menu`.
		- **Any command or repo task, except the floor.** A repo may grant any command or its own task, and the check refuses only grants that match the floor. Every repo is self-serve. A repo can widen its reach by editing its own task, and a floor written as command patterns misses whatever the patterns don't spell out. Reply `floor`.
		- **No self-grants.** Keep today's rule: every routine action waits for your go in its pane. Nothing new can go wrong, and "sync my gardens" stays blocked whenever it is relayed. Reply `none`.
		- To change the floor itself, add or strike lines under Recommendation and reply with the option word.
	- ## Evidence
		- The proposal's design: [`openspec/changes/repo-pre-authorized-actions/design.md` on the branch](https://github.com/codekiln/dotfiles/blob/983-repo-pre-authorized-actions/openspec/changes/repo-pre-authorized-actions/design.md), with the harness table and Open Questions.
		- The line a garden would carry in `.rulesync/permissions.jsonc`:
			- ```jsonc
			  "permission": { "bash": { "mise run repo:sync": "allow" } }
			  ```
		- Copilot CLI's limit, from rulesync's `src/features/permissions/copilotcli-permissions.ts`: "the CLI's `permissions.allow`/`ask`/`deny` rule arrays are accepted only in MDM/enterprise managed settings".
		- Claude Code reads its `autoMode` key only from user, local and managed settings, so a repo can't steer the classifier. The proposal keeps that boundary and grants one exact command through `permissions.allow` instead.
		- Your words that started it, relayed by work-manager: "I would like to have an ability to have each garden or actually each repo make it so that it can pre-authorize itself." And: "There's nothing really special about Knowledge Garden repositories, but there are a whole class of repositories that are not like regular source code repositories that have rigid ci."
	- ## My Decision
		- **Choice:**
		- **Reason:**
	- ## Outcome
		-
