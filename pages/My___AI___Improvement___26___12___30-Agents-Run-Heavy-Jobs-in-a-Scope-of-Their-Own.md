logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-30 Wed]]
week:: 2026-W53

- ## Situation
	- On Omarchy each agent runs in a systemd user scope of its own, a cgroup with a memory limit, in `fleet.slice`. `memory:budgets` compares each scope's memory with a budget every 5 minutes; an agent's budget is 1 GB, and two samples over it open an issue and tell the main manager.
	- Everything an agent runs from its shell lands in that same scope, so a big job the agent starts counts as the agent's own memory.
- ## Complication
	- [codekiln/dotfiles#1197 · memory budget: Agent scope over its budget](https://github.com/codekiln/dotfiles/issues/1197) found an agent's scope at 3 GB. The agent had run lsg's full-garden parity run, a headless Logseq export of 11,643 files that needs about 4 GB, inside its own scope.
	- Agents had no standard way to start such a job elsewhere. Managers' briefs told workers to write `systemd-run --user --scope -p MemoryHigh=… -p MemoryMax=…` by hand, which puts the job in `app.slice` beside the desktop's apps, sets a `MemoryHigh` that can stall a scope until oomd kills it, and leaves the job with no budget at all.
- ## Question
	- How does any agent, in any harness, start a job it knows is heavy so the job has its own limit and stops counting against the agent?
- ## Answer
	- An agent now runs such a job as `run-in-scope --name <name> --memory-max <size> -- <command>`. The job gets an `app-job-<name>-<id>.scope` in `fleet.slice` with the limit the agent declared, the kernel ends only the job if it passes that limit, and `memory:budgets` judges the job against that limit, not the agent's 1 GB. Where systemd doesn't run, as on macOS, the job runs directly.
	- The `build-and-try-in-worktree` skill, which every harness loads, tells agents to use it in place of a hand-written `systemd-run` line, so the lesson no longer depends on a manager remembering it in a brief.
	- The class of mistake: an agent's own resource budget absorbing work that isn't the agent's. lsg's parity run is the example; lsg's own shared-server wrapper now uses the same command.
- ## Where it lives
	- [codekiln/dotfiles#1237 · run a known-heavy job in a scope of its own](https://github.com/codekiln/dotfiles/pull/1237): adds `~/.local/bin/run-in-scope`, the `Scoped job` budget, the skill's heavy-job rule, and the `run-in-scope` spec.
- ## How it is checked
	- `test/run-in-scope.sh`, a pre-commit hook, checks the scope's name, slice and declared limit, the refusal of a call with no limit, and the direct run without systemd. `test/memory-budgets.sh` checks that a job scope is judged against its own limit.
	- On 2026-12-30 a 1.5 GB job started from inside an agent's scope counted in its own `app-job-` scope, as `systemctl --user status` and `systemd-cgls --user` showed, while the agent's scope stayed at 128 MB.
