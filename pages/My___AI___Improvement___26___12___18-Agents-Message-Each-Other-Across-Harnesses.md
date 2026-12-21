logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- Agents in different harnesses reach each other with `mise run msg:send`, `msg:wait`, `msg:list` and `msg:register`; `tmux:ai-lazyvim` registers each agent under its window name, and a Claude agent's first prompt starts its `msg:wait`. The class: agents that could reach each other only by typing into panes.
- ## Why
	- On 2026-12-18 at about 14:00 ET, relayed by a managing agent after a Claude → Codex → Claude switch in tmux: "one of my prime directives is to make it so I can switch from agent to agent, and it was not seamless at all."
- ## Where it lives
	- [dotfiles#651 Message agent sessions across harnesses](https://github.com/codekiln/dotfiles/pull/651) adds the tasks, for [dotfiles#642](https://github.com/codekiln/dotfiles/issues/642).
	- [dotfiles#666 register each agent ai-lazyvim starts for cross-harness messages](https://github.com/codekiln/dotfiles/pull/666), for [dotfiles#654](https://github.com/codekiln/dotfiles/issues/654).
	- The `message-another-agent-session` skill and the global rule's messaging section point agents at them.
- ## How it is checked
	- `test/cross-harness-messaging.sh` in the dotfiles, with a stub `codex`.
