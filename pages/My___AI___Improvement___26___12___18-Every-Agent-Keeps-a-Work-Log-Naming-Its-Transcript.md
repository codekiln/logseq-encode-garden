logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- `tmux:ai-lazyvim` refuses to start an agent without `--log <file>`, and appends a launch entry with the agent's own transcript path, so another harness can pick up the work. The class: agent sessions that can't be found or resumed from outside their harness.
- ## Why
	- On 2026-12-18 at about 14:00 ET, relayed by a managing agent after a Claude → Codex → Claude switch in tmux: "one of my prime directives is to make it so I can switch from agent to agent, and it was not seamless at all."
- ## Where it lives
	- [dotfiles#646 every agent ai-lazyvim starts keeps a work log naming its transcript](https://github.com/codekiln/dotfiles/pull/646), for [dotfiles#643](https://github.com/codekiln/dotfiles/issues/643).
- ## How it is checked
	- `test/tmux-ai-lazyvim-work-log.sh` in the dotfiles.
