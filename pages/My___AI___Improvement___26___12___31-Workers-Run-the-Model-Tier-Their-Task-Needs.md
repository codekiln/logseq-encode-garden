logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- My managing agents start workers with `tmux:ai-lazyvim` in my dotfiles, in Claude Code, Codex, Copilot CLI or Cursor. The launcher passed `--model` only when the manager named one. A Claude worker started without it ran the model I set for my own interactive sessions.
	- The skills that brief managers said to use `--model sonnet` for routine work and `--model opus` where the work warranted it.
- ## Complication
	- On [[2026-12-31 Thu]] delegated work used up my weekly Fable quota, routine reviews included. A count of running agents that evening found 15 Claude processes started with `--model fable` and 8 with no `--model`. Several finished reviews sat waiting at quota prompts.
	- At 18:25 I set the tiers: most substantive work at the Opus level, the Sonnet level only for very easy and narrowly specified tasks, and the Fable level only for exceptional hard problems, ideally chosen by me. A worker never inherits the manager's model by default.
- ## Question
	- How does every worker start on the tier its task needs, and the scarcest model go only where someone wrote down why?
- ## Answer
	- The launcher now chooses every agent's model from my tier for the task: easy, standard or exceptional. With no `--model` or `--tier` it runs the standard tier, Opus for Claude today, and the worker's work log says why. The exceptional tier, named by `--tier exceptional` or by a model such as `--model fable`, is refused without `--model-reason`, and so is a model the tier table doesn't list. The refusal tells the manager to launch at standard and bring me the choice when I haven't made it.
	- The tiers stay apart from the models that serve them. A table in my dotfiles maps each tier to each harness's native model, so a new model changes one row and the tiers stay.
	- A new skill, `choose-a-worker-model`, tells managers in every harness how to pick the tier, with examples, and sends usage questions to [[My/AI/Rule/Check-My-Harness-Usage-Yourself]].
	- The class of mistake: a costly default chosen by omission. A worker ran whatever model happened to be set because no one had to choose. The fix makes the default a decision I made and asks for a written reason for the scarce tier in any harness, rather than naming one model.
- ## Where it lives
	- [codekiln/dotfiles#1329 · workers run the model tier their task needs](https://github.com/codekiln/dotfiles/pull/1329): the tier table, the `agents:model` task, the launcher's `--tier` and `--model-reason`, and the `choose-a-worker-model` skill, for [codekiln/dotfiles#1323 · route worker models by task cost](https://github.com/codekiln/dotfiles/issues/1323).
	- The pre-launch quota check and the handoff of a quota-held task follow on the same issue.
- ## How it is checked
	- `test/agents-model.sh` in my dotfiles checks the choice for Claude, Codex, Copilot and Cursor, and `test/tmux-ai-lazyvim-model-tier.sh` checks that a stub Claude started with no flag gets `--model opus` and that `--model fable` with no reason opens no window. Both run in the pre-commit hooks.
