logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- Every 15 minutes each of my machines installs a new [[Person/codekiln/GitHub/logseq-gardener]] release, checks its Neovim plugin out at the same tag, and restarts each Neovim I have left idle for five minutes onto it with Neovim's `:restart`, keeping its buffers, windows, cursors and sidekick.nvim attachment. A restarted Neovim says `lsg <new> is running; this Neovim restarted onto it from <old>.` A Neovim with unsaved changes or a running terminal job is never restarted; it says once what it waits for.
- ## Why
	- [[2026-12-20 Sun]], relayed by gardener-manager in [codekiln/dotfiles#836 Bring each new logseq-gardener release to every machine and Neovim automatically](https://github.com/codekiln/dotfiles/issues/836): "I also shouldn't be expected to have to restart NeoVim myself."
	- lsg publishes several releases a day, and each one reached me only after someone upgraded the binary, advanced the plugin and restarted every Neovim by hand. The plugin's version also lived in `lazy-lock.json`, so the next `chezmoi apply` could move the plugin back while the binary stayed new.
- ## Where it lives
	- [codekiln/dotfiles#851 lsg:update: bring each lsg release to the binary, its plugin and idle Neovims](https://github.com/codekiln/dotfiles/pull/851) adds the `lsg:update` and `lsg:restart-nvims` mise tasks, `lsg-update.timer` on Omarchy, the `com.codekiln.lsg-update` launchd agent on macOS, and the plugin spec that loads lsg's plugin from the binary's tag outside `lazy-lock.json`. Its spec is `openspec/specs/lsg-update` in the dotfiles.
	- Before a restart it asks `mise run nvim:idle`, per [[My/AI/Rule/Reload-My-Neovim-After-You-Change-a-File]].
- ## How it is checked
	- `test/lsg-update.sh` in the dotfiles runs in the pre-commit hook: minimal Neovims in a private tmux server, where an idle one restarts with its windows and cursor and ones with unsaved changes or a terminal job stay as they are.
	- On Omarchy, `journalctl --user -u lsg-update` shows each run; on macOS, `~/.local/state/lsg-update/launchd.log`.
