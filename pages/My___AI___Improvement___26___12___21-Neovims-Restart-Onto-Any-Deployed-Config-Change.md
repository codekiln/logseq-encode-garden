logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- Each Neovim records a fingerprint of its config when it starts, and the machine restarts any idle Neovim whose fingerprint differs from the deployed config, with the same safety checks as before. A managing agent no longer messages its workers to restart their own Neovims after a config change. The class: a running process keeps the config it started with, and only one kind of change, a new lsg release or lsg setting, was ever brought into it.
- ## Why
	- On 2026-12-21, after [codekiln/dotfiles#917](https://github.com/codekiln/dotfiles/pull/917) changed Mason's PATH and the LSP servers, tend-dotfiles-9 found that `lsg:restart-nvims` restarted nothing, and dot-manager had to message about twelve agents by hand to restart their Neovims. dot-manager asked for the class to be fixed rather than another per-file check.
- ## Where it lives
	- [codekiln/dotfiles#922 Restart a Neovim that runs an older Neovim config, not only an older lsg](https://github.com/codekiln/dotfiles/pull/922) adds `lua/config/fingerprint.lua` and the `nvim:restart-stale` task, which `lsg:update`'s 15-minute timer and `mise run update` both run. It closes [codekiln/dotfiles#920](https://github.com/codekiln/dotfiles/issues/920).
	- `openspec/specs/nvim-restart-stale` in the dotfiles states the behavior.
- ## How it is checked
	- `test/nvim-restart-stale.sh` in the dotfiles runs on every commit that touches the task or the config: a Neovim with a stale fingerprint restarts, a current one is left running, and one with unsaved changes is kept. `test/lsg-update.sh` checks the lsg plugin side.
