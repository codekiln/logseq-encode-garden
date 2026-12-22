logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- `tmux:ai-lazyvim` runs `claude-code:trust-ghq` on the folder before it starts Claude Code, then watches the agent's pane with `tmux:check-prompts --pane` for up to 30 seconds and prints any prompt the agent stopped at, in any harness. The class: a launcher that reports success while the agent it started sits at a prompt.
- ## Why
	- [dotfiles#859 tmux:ai-lazyvim leaves a worker at Claude Code's folder-trust prompt](https://github.com/codekiln/dotfiles/issues/859), 2026-12-20: a worker in a fresh folder sat at Claude Code's trust prompt for nearly two hours, and nothing told its manager.
- ## Where it lives
	- [dotfiles#860 trust a ghq folder first, and report an agent waiting at a prompt](https://github.com/codekiln/dotfiles/pull/860), for [dotfiles#859](https://github.com/codekiln/dotfiles/issues/859). It builds on [[My/AI/Improvement/26/12/18-Report-an-Agent-Pane-Waiting-on-a-Prompt]].
- ## How it is checked
	- `test/tmux-ai-lazyvim-start-prompt.sh`, run by Lefthook.
