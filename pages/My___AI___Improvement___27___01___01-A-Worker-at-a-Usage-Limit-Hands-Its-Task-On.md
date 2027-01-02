logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2027-01-01 Fri]]
week:: 2026-W53

- ## Situation
	- Each Claude model draws on the usage limits every model shares, the five-hour and weekly ones, and some also have a weekly limit of their own, such as Fable's. `usage:report --pool-state` in my dotfiles reads how much of each is left.
	- `tmux:ai-lazyvim` starts workers at a model tier, and `agents:wake` messages an agent stopped at a limit once that limit resets.
- ## Complication
	- On the evening of 2027-01-01, seven workers in one of my sessions sat at Fable's weekly limit, which resets on Jan 5, while the shared limits had room. Opus could have carried each task on that night.
	- Nothing told their manager the task could move, nothing recorded where each worker's work stood, and a new launch on Fable would have stopped at the same limit.
- ## Question
	- When a limit runs out, how does a task keep moving without anyone spending a reset or asking me to read usage?
- ## Answer
	- The launcher reads the limits a new agent draws on before it opens a window. With room, or when usage can't be read, the agent starts. When only the model's own limit is used up, the launcher starts the standard tier's model and says why. When a shared limit is used up, it opens no window and writes a handoff to the work log: the task, folder, git head, uncommitted changes and owner.
	- `agents:wake` hands off an agent already stopped at a limit, once per limit. It writes a line to the agent's work log and messages its owner, saying where the work stands and which limit ran out. When only the model's own limit ran out and the standard tier has room, it gives the two commands that move the task now. Otherwise, it says the agent continues after the reset.
	- The class of mistake: a task left stranded at a limit that only one model has, when another model could carry it.
- ## Where it lives
	- [codekiln/dotfiles#1374 · hand a worker's task on at a usage limit](https://github.com/codekiln/dotfiles/pull/1374): the usage check in `tmux:ai-lazyvim`, the handoff in `agents:wake`, and the OpenSpec change `2027-01-01-hand-off-stranded-workers`, for [codekiln/dotfiles#1323](https://github.com/codekiln/dotfiles/issues/1323).
	- The `choose-a-worker-model` and `tmux-ai-lazyvim` skills in my dotfiles: they tell managers in every harness what a held launch and a handoff mean.
- ## How it is checked
	- `test/agents-quota.sh` in my dotfiles decides start, switch and hold from a fake `usage:report` with readings for Claude, Codex, Cursor and Copilot.
	- `test/tmux-ai-lazyvim-quota.sh` checks that a Fable launch with Fable's limit spent starts Opus, and that a launch with a shared limit spent opens no window and leaves a handoff.
	- `test/agents-wake.sh` checks that each stopped worker's owner gets one handoff with the right next step, and that a dismissed window gets none.
