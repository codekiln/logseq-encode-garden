logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- A change to the dotfiles' settings for [[Person/codekiln/GitHub/logseq-gardener]]'s Neovim plugin, such as turning off the line through finished tasks, now restarts each Neovim I have left idle for five minutes, the same way a new lsg release does. A restarted Neovim says `lsg's changed settings are loaded; this Neovim restarted on <tag> to load them.` Neovims started before lsg releases began restarting them are restarted onto the installed release too.
- ## Why
	- [[2026-12-20 Sun]], relayed by gardener-manager in [codekiln/dotfiles#853 Running Neovims pick up a changed lsg spec, not only a new lsg release](https://github.com/codekiln/dotfiles/issues/853): I asked not to have to restart Neovim myself.
	- `strikethrough = false` merged into the plugin settings, but a running Neovim restarted only for a new release, so the line stayed in every Neovim I had open.
- ## Where it lives
	- [codekiln/dotfiles#854 lsg:restart-nvims: a changed lsg spec restarts idle Neovims, as a release does](https://github.com/codekiln/dotfiles/pull/854): the plugin spec records its own hash when Neovim starts, and `lsg:restart-nvims` restarts a Neovim whose hash differs from the deployed file. Its spec is `openspec/specs/lsg-update` in the dotfiles.
	- It builds on [[My/AI/Improvement/26/12/20-New-lsg-Releases-Reach-Every-Neovim-Without-Me]], and asks `mise run nvim:idle` before a restart, per [[My/AI/Rule/Reload-My-Neovim-After-You-Change-a-File]].
- ## How it is checked
	- `test/lsg-update.sh` in the dotfiles runs in the pre-commit hook: headless Neovims in a private tmux server restart once after the spec changes and not again, and ones started without a recorded hash or from lazy.nvim's old plugin folder restart once.
