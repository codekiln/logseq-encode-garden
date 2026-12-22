logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- `mise run tmux:switch-harness -- --to <harness>` parks each session's idle window-0 manager after the last window and puts the other harness's manager in window 0 with a handoff in the outgoing manager's work log; a busy, prompted or half-typed manager is skipped. The class: a harness switch that takes many manual steps and loses context.
- ## Why
	- On 2026-12-18 at about 14:00 ET, relayed by a managing agent after a Claude → Codex → Claude switch in tmux: "one of my prime directives is to make it so I can switch from agent to agent, and it was not seamless at all."
- ## Where it lives
	- [dotfiles#656 switch a session's manager to another harness and back with one command](https://github.com/codekiln/dotfiles/pull/656), for [dotfiles#644](https://github.com/codekiln/dotfiles/issues/644). It builds on [[My/AI/Improvement/26/12/18-Switch-a-Worker-Between-Harnesses]].
- ## How it is checked
	- `test/tmux-switch-harness.sh` in the dotfiles, with stub harnesses on a private tmux server.
