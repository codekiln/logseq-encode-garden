logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2027-01-01 Fri]]
week:: 2026-W53

- ## Situation
	- A timer runs `fleet:watch` every 30 minutes. It asks `tmux:reap-workers --states` for each agent window's state and messages the main manager about every worker in the state `idle-undismissed`: sitting at an empty prompt with nothing to show its work is done.
	- `tmux:wait-on` lets a worker mark its window as waiting on me, so the reaper keeps it open and a manager tells me.
- ## Complication
	- Two kinds of waiting worker looked idle. One had ended its turn while a background command it started kept running, such as a test suite; Claude Code shows "N shells" under its input box then. The other was waiting on its manager, for its turn at the one full test run or for a free worker slot, and had no way to say so, because `tmux:wait-on` means waiting on me.
	- On the night of 2026-12-31, `fleet:watch` reported six such workers across three sessions as idle on every pass, so the main manager was woken over and over about workers that needed nothing.
- ## Question
	- How does the fleet tell a worker that is waiting on something known from one that is really idle?
- ## Answer
	- The reaper checks the agent's process tree. A shell the agent started that is still running counts as work under way, and the worker reads `active` with the command named. The listener every worker keeps for messages doesn't count.
	- A worker waiting on its manager runs `tmux:wait-on --on manager "<reason>"`. `--states` names it `waiting-manager`, which `fleet:watch` never reports and the worker limit doesn't count. A plain `tmux:wait-on` still means waiting on me.
	- A worker that is really idle is still reported.
	- The class of mistake: calling a worker idle when it is waiting on something the reaper could read or the worker could name.
- ## Where it lives
	- [codekiln/dotfiles#1360 · workers waiting on a known thing aren't reported idle](https://github.com/codekiln/dotfiles/pull/1360): the reaper's process-tree check, `tmux:wait-on --on manager`, and the OpenSpec change `2027-01-01-report-only-unknown-waits`, for [codekiln/dotfiles#1357](https://github.com/codekiln/dotfiles/issues/1357).
	- The `tmux-ai-lazyvim` skill in my dotfiles, under "Wait on your manager": it tells workers in every harness to mark a wait for a turn.
- ## How it is checked
	- `test/tmux-worker-lifecycle.sh` in my dotfiles gives a worker with a background command `active`, a worker whose only running shell is its listener `idle-undismissed`, and a wait on the manager `waiting-manager`.
	- `test/fleet-watch.sh` checks that neither waiting worker becomes a finding, and `test/tmux-reap-workers.sh` checks that `--on` is set, cleared and limited to codekiln or manager.
