logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- Each computer has a main manager, the manager of its primary garden, and it wakes the other managing agents and their workers when my usage comes back after a limit. It wakes them by message, never by pressing Enter in their panes.
	- A timer outside every agent runs a wake task on resume and every 15 minutes, so a reset during a suspend no longer leaves the fleet stopped.
- ## Why
	- At midday on 2026-12-19 I said: "each computer should have a main manager. one of the main manager's jobs is to reawaken the other managing agents after usage credits come back. on this omarchy, it's the gardens manager. on my work computer it's one that manages my work garden."
	- That morning the laptop slept across the 9am reset. Claude Code's automatic continue didn't run after the resume, and five panes sat on "Your usage limit has reset · enter to continue" until a manager messaged each one.
- ## Where it lives
	- [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] holds the rule and what each harness does at its limit, linked from [[My/AI/Agent/Fleet]] and [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]].
	- [codekiln/dotfiles#769 · agents:wake: wake agents stalled at a usage limit, and a timer that wakes the main manager](https://github.com/codekiln/dotfiles/issues/769) asks for the wake task and its systemd and launchd timers.
- ## How it is checked
	- The dotfiles issue asks for a test of the wake task with panes and transcripts captured from real limit stops. Until it merges, nothing checks it mechanically.
