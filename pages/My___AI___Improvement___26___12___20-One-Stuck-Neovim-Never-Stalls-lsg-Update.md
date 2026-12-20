logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- Before an agent's task asks one of my Neovims anything over its socket, it checks within a second whether that Neovim can answer. A Neovim that gives no answer, or waits at a prompt, is skipped with a line saying why, so one stuck Neovim no longer stalls `lsg:update`, `nvim:idle`, `nvim:reload` or `nvim:merge-request`.
	- The unsaved-text notice in my Neovim is one line until LazyVim's notifier loads, so it can't stop Neovim at Press ENTER, and it leaves out swap files that tests left behind. Tests keep their swap files out of my real swap folder, and a pre-commit check fails a test that doesn't.
- ## Why
	- [[2026-12-20 Sun]] at 15:29, the first automatic pickup of an lsg release restarted garden-manager's Neovim and then hung for 10 minutes until systemd stopped it, and my other Neovims never got the release. That Neovim had reached its memory limit and answered nothing, and it also sat at Press ENTER on a warning listing 15 swap files, 12 of them left by tests.
- ## Where it lives
	- [codekiln/dotfiles#857 · lsg pickup: skip a Neovim that can't answer, and keep notices to one line](https://github.com/codekiln/dotfiles/pull/857) adds `nvim/_answers.sh` to the mise tasks and changes `lua/config/recover_unsaved.lua`, for [codekiln/dotfiles#855 · lsg pickup hung on a restarted Neovim stuck at recover_unsaved's hit-enter prompt](https://github.com/codekiln/dotfiles/issues/855).
	- [codekiln/dotfiles#856 · Two Neovims on Neovim 0.13 and lsg 0.0.152 grew to 1.9 GB and stopped answering RPC](https://github.com/codekiln/dotfiles/issues/856) tracks why the Neovims grew that large.
	- [[My/AI/Improvement/26/12/20-New-lsg-Releases-Reach-Every-Neovim-Without-Me]] is the pickup this keeps moving.
- ## How it is checked
	- `test/lsg-update.sh` and `test/nvim-reload.sh` in the dotfiles stop a Neovim with SIGSTOP, and put one at Press ENTER, then check that the task skips each with its line and ends within seconds. `test/nvim-recover-unsaved.sh` checks that the startup notice fits on one line and leaves out test leftovers. lefthook runs `test/check-tests-keep-nvim-swap.sh` on every change under `test/`.
