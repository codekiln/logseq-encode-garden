logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- Each worker's agent runs in a scope the kernel caps at 8 GiB, so a runaway test ends inside that worker. A manager's agent and Neovim may not swap, so [[systemd/oomd]]'s swap kill never picks them.
	- An agent started by hand in a pane is put into a scope of its own the next time tmux starts or a worker launches, and `tmux:check-managers` reports one still outside.
	- A worker's first prompt opens with the sandbox rule: mise stays on its real folders when a test points `XDG_*` at a fresh profile, and a sandbox goes under `~/.cache`, since `/tmp` is RAM.
- ## Why
	- [[2026-12-20 Sun]] 10:46: oomd killed the three managers while a worker's headless LazyVim test on `/tmp` grew to 17.1 GB, the second fleet loss in two days. The managers had been started by hand and sat in a terminal's scope, and the swap kill takes the scope using the most swap, so the idle managers went before the worker at fault. The record is [logseq-garden#78 · Record the 2026-12-20 out-of-memory kills](https://github.com/codekiln/logseq-garden/pull/78).
- ## Where it lives
	- [dotfiles#850 · tmux scopes: memory limits by role, and agents left outside a scope get one](https://github.com/codekiln/dotfiles/pull/850) changes `tmux:ai-lazyvim`, `tmux:server-scope` and `tmux:check-managers`, and records the sizing in `tmux/_scope.sh` and the change's `design.md`.
	- [dotfiles#844 · Keep a runaway worker from getting managers killed by systemd-oomd](https://github.com/codekiln/dotfiles/issues/844) is the issue it closes.
- ## How it is checked
	- `test/tmux-server-scope-panes.sh` in the dotfiles runs against the real systemd user manager: it starts a manager and a worker outside scopes, checks that `tmux:check-managers` reports both, runs `tmux:server-scope`, and checks each scope's limits and that a pane with no agent stayed put.
	- `test/tmux-ai-lazyvim-systemd-scope.sh` and `test/tmux-ai-lazyvim-prompt-file.sh` check the limits on new scopes and the sandbox line in a worker's prompt. All run in the dotfiles' pre-commit hook.
