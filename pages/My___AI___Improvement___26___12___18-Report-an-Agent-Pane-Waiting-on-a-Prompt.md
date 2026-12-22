logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- `mise run tmux:check-prompts` lists every agent pane, in any session and harness, that is held at a permission, trust or question prompt, so a manager or I can answer it. The class: an agent stopped silently where nobody is looking.
- ## Why
	- On 2026-12-18 at about 14:00 ET, relayed by a managing agent after a Claude → Codex → Claude switch in tmux: "one of my prime directives is to make it so I can switch from agent to agent, and it was not seamless at all." A Codex prompt had held a manager for two hours that day.
- ## Where it lives
	- [dotfiles#650 report agent panes waiting on a prompt](https://github.com/codekiln/dotfiles/pull/650), for [dotfiles#645](https://github.com/codekiln/dotfiles/issues/645).
- ## How it is checked
	- `test/tmux-check-prompts.sh` in the dotfiles, against captured screens from Claude Code, Codex, Copilot CLI and cursor-agent.
