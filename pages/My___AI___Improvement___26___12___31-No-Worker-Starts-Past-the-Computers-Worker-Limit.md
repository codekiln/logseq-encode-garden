logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- A managing agent starts each worker in its own tmux window with `tmux:ai-lazyvim`, the launcher in my dotfiles. Since [codekiln/dotfiles#1326](https://github.com/codekiln/dotfiles/pull/1326) the launcher refuses a new agent when available memory is below one agent's budget.
- ## Complication
	- On 2026-12-31 the PowerSpec ran out of memory with 31 windows in one session while managers kept starting workers. A memory reading falls only after workers have grown, so several launches in a row each passed the check, and then together ran the computer out of memory. That night I set a limit: at most 6 workers at work across the computer besides managers, and at most 3 in one session.
- ## Question
	- How does a manager learn that the computer already has enough workers at work, before memory runs short?
- ## Answer
	- Before it opens a worker's window, `tmux:ai-lazyvim` counts the workers at work from `tmux:reap-workers --states`, and it refuses with exit 6 and the counts when the computer or the session is at its limit. A worker parked at my prompt or at a usage limit doesn't count, and neither does one that is dismissed. The defaults, 6 and 3, deploy with the dotfiles, and a machine's `machine.toml` overrides them or sets 0 to turn one off. Only I start a worker past the limit, with `--despite-limit "<reason>"`, which the work log records.
	- The class of mistake: admitting new work on a reading that lags the load it measures. Memory, read at launch, is the example; a count of the work already admitted doesn't lag.
- ## Where it lives
	- [codekiln/dotfiles#1334 · fleet:watch reports only new findings](https://github.com/codekiln/dotfiles/pull/1334) carries the limit file `~/.config/agents/worker-limits.toml`, the count in `tmux/_capacity.sh` and the launcher's refusal, under [codekiln/dotfiles#1320 · dismiss finished agent workers promptly and reap before admitting new work](https://github.com/codekiln/dotfiles/issues/1320).
	- The `tmux-ai-lazyvim` skill tells a manager what exit 6 means and that the override is mine.
- ## How it is checked
	- `test/tmux-ai-lazyvim-capacity.sh` in the dotfiles checks under, at and over each limit, parked workers, `--manager`, `--despite-limit` and the `machine.toml` overrides. It runs from the dotfiles' pre-commit hooks.
