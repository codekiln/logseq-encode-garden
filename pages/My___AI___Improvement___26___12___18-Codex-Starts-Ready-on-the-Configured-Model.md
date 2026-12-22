logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- Before it starts Codex, `tmux:ai-lazyvim` runs the new `codex:ready` task, which trusts the dotfiles' hooks through Codex's app server, and passes the configured model, which Codex 0.178.0 ignores in `config.toml`. The class: a harness that starts held at a prompt or on the wrong model after a switch.
- ## Why
	- On 2026-12-18 at about 14:00 ET, relayed by a managing agent after a Claude → Codex → Claude switch in tmux: "one of my prime directives is to make it so I can switch from agent to agent, and it was not seamless at all."
- ## Where it lives
	- [dotfiles#655 start Codex from tmux:ai-lazyvim ready, on the configured model](https://github.com/codekiln/dotfiles/pull/655), for [dotfiles#633](https://github.com/codekiln/dotfiles/issues/633) and [dotfiles#641](https://github.com/codekiln/dotfiles/issues/641).
- ## How it is checked
	- `test/tmux-ai-lazyvim-codex-ready.sh` in the dotfiles, against a stub app server.
