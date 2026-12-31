logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-30 Wed]]
week:: 2026-W53

- ## Situation
	- Agents leave finished work on my computer: merged worktrees, local branches whose pull requests squash-merged, workers' tmux windows, and caches that rebuild themselves. Until now each cleanup started with an agent asking me whether something could go.
	- `cleanup:nightly` in my dotfiles reclaims only what it can prove finished and regenerable. It keeps anything unpublished, active or uncertain, and records the reason in a morning ledger under `~/.local/state/nightly-cleanup/ledger/`.
- ## Complication
	- I asked for a predictable cleanup before I wake in place of repeated requests for approval ([codekiln/dotfiles#1238](https://github.com/codekiln/dotfiles/issues/1238)). A run at a fixed hour only works if every agent knows that hour. An agent in the middle of a change at 04:00 would see its windows and caches held back, and would leave a worktree it meant to remove for the next night.
	- No agent rule named a time, and the task ran on no schedule.
- ## Question
	- How does every agent, in every harness, learn when the nightly cleanup runs and what to finish before it?
- ## Answer
	- Two scheduled jobs on every Mac and Omarchy machine: at 03:30 `cleanup:nightly --notice --apply` messages each live agent session, and at 04:00 the run starts. A machine only plans until its `machine.toml` opts in.
	- A global rule in every harness says the time, and that before 04:00 an agent pushes its branch, records its handoff in its work log, and removes its worktree once its pull request has merged. `mise run cleanup:nightly --when` prints the times and whether this machine applies the cleanup.
	- The class of mistake: a scheduled chore that changes agents' working space without telling them when. The agent learns the time from the rule and from the night's message, so it finishes its own work before the chore runs.
- ## Where it lives
	- [codekiln/dotfiles#1263 · Schedule the nightly cleanup, planning until a machine opts in](https://github.com/codekiln/dotfiles/pull/1263): the two jobs, the global rule, and a guard fix that had kept every Mac run from doing anything.
	- [codekiln/dotfiles#1242 · Schedule the nightly cleanup and turn it on for Myriad](https://github.com/codekiln/dotfiles/issues/1242): the issue for this step of the install plan.
	- [codekiln/logseq-encode-garden#1112 · List the nightly-cleanup jobs](https://github.com/codekiln/logseq-encode-garden/pull/1112): the two jobs on [[My/Dotfiles/Scheduled-Jobs]].
- ## How it is checked
	- `test/upkeep-jobs.sh` in my dotfiles renders both jobs for launchd and systemd from their one declaration. `test/nightly-cleanup.sh` checks the notice: it messages each live session and skips stale ones. Both run in the pre-commit hooks.
	- No check yet shows that an agent acts on the rule before 04:00. The ledger lists every worktree and branch the run kept and why.
