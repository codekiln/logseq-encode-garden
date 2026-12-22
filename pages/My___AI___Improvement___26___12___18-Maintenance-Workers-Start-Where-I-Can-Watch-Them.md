logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- The dotfiles maintenance skills start each worker in the `tmux-ai-lazyvim` layout, the agent beside LazyVim, never as `claude -p`, `codex exec` or another print-mode run; the only exception is `codekiln-review`'s short helpers. The class: workers that run where nobody can see or answer them.
- ## Why
	- [dotfiles#694 start dotfiles maintenance workers in the tmux-ai-lazyvim layout](https://github.com/codekiln/dotfiles/issues/694), 2026-12-18: print-mode workers showed nothing until they ended, so I couldn't see, steer or answer them.
- ## Where it lives
	- [dotfiles#695 start maintenance workers in the tmux-ai-lazyvim layout, not print mode](https://github.com/codekiln/dotfiles/pull/695), for [dotfiles#694](https://github.com/codekiln/dotfiles/issues/694), citing [[My/AI/Rule/Dev/Workflow/Visible-and-Steerable-Workers]].
- ## How it is checked
	- `test/no-print-mode-workers.sh`, run by Lefthook, fails when a maintenance skill starts a print-mode worker.
