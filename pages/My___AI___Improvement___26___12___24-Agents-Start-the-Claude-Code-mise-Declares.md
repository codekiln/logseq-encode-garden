logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-24 Thu]]
week:: 2026-W52

- ## What changed
	- `tmux:ai-lazyvim` starts the copy of an agent that `mise which` gives for the agent's folder, whatever copy PATH finds first, and says which PATH copy it passed over. On every `chezmoi apply`, `tool:prune-undeclared:npm` removes the npm globals in `~/.local` whose commands mise provides. A tmux server the launcher starts no longer keeps that run's `usage_*` and `MISE_TASK_*` variables, which every pane on the server inherited. The class: a launcher that trusts the caller's PATH or environment, so an install that mise doesn't manage, or a leftover variable, decides what a new agent runs.
- ## Why
	- 2026-12-24: codekiln said: "This isn't the first time this has happened. It's happened at least once before. And at that point in time, I think I exited out and then restarted. I think it happens when ChatGPT dot starts a tmux session."
	- On 2026-12-22 and 2026-12-23, managers that the launcher started ran [[Claude Code]] 2.1.175, an npm global in `~/.local/bin`, and `/remote-control` refused it as too old. A fresh shell ran mise's 2.1.348. The tmux server that ChatGPT dot started through `mise run tmux:ai-lazyvim` had `~/.local/bin` ahead of mise's installs in its PATH. A `mise run` given an activated PATH with that folder added in front reproduces that order exactly, and the launcher started whatever `command -v claude` found. The same server handed every pane the `usage_session` of the manager it was started for. Which step of dot's launch added `~/.local/bin` is not confirmed, because no local record of that command exists.
- ## Where it lives
	- [dotfiles#1077 Start mise's copy of the agent, prune npm globals that shadow it](https://github.com/codekiln/dotfiles/pull/1077), for [dotfiles#1076](https://github.com/codekiln/dotfiles/issues/1076): the launcher change, the npm prune task and the server environment fix.
	- [[mise]], which declares every agent harness the launcher starts.
- ## How it is checked
	- `test/tmux-ai-lazyvim-agent-through-mise.sh`, run by Lefthook, puts a stale `claude` ahead of a stub mise's copy on PATH and fails unless mise's copy runs. It also fails when a server the launcher starts keeps a `usage_` variable. `test/prune-undeclared-npm.sh` drives the prune against stub `npm` and `mise` binaries and a fake prefix.
