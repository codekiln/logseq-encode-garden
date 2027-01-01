logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- Each computer has a main manager, an agent in window 0 of the primary garden's tmux session, which wakes other agents after a usage limit and keeps the fleet tidy, per [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]]. It checked on the fleet with a recurring model turn: a cron prompt that ran the status tasks and read their output.
- ## Complication
	- On 2026-12-31 encode-manager's check-in ran 48 times at about 500,000 tokens each, mostly to find nothing new. Its cron was stopped and a stopgap script took over. Nothing recorded the computer's health where an agent on another computer could read it.
- ## Question
	- How does the main manager hear of a change in the fleet without spending a model turn to learn that nothing changed?
- ## Answer
	- A timer runs `fleet:watch` every 30 minutes. It runs the same status checks as scripts and messages the main manager only of findings it hasn't told it of: an agent at a prompt only I answer, a stalled agent, a manager set up wrong, and a worker finished but not dismissed. A quiet fleet costs no model turn. Each run also writes a health record of counts and ages, with no paths, prompt text or account figures.
	- The class of mistake: a recurring model turn used to watch for a change a script can detect. The 48 runs are the example.
- ## Where it lives
	- [codekiln/dotfiles#1339 · fleet:watch reports only new findings](https://github.com/codekiln/dotfiles/pull/1339), for [codekiln/dotfiles#1320 · dismiss finished agent workers promptly and reap before admitting new work](https://github.com/codekiln/dotfiles/issues/1320), adds `fleet:watch`, its systemd timer and its launchd agent.
	- [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] says the main manager keeps no recurring check-in, and [[My/Dotfiles/Scheduled-Jobs]] lists the new job.
- ## How it is checked
	- `test/fleet-watch.sh` in the dotfiles checks the first report, a repeat, a finding that only aged, a new finding told alone, a failed send tried again, a manager with no listener, and the health record. It runs from the dotfiles' pre-commit hooks.
