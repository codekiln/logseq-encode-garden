logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- My Neovim keeps swap files again. When a Neovim with unsaved edits is killed, the next Neovim that opens the file puts the unsaved text back in the buffer, unsaved, with a notice, and one `u` brings back the saved file. No E325 prompt appears for any swap file.
	- When an agent saved the file after the kill, the buffer keeps the agent's version and `:RecoverUnsavedDiff` shows the lost text beside it. On start, a notice names any file still waiting with unsaved text.
- ## Why
	- [[2026-12-20 Sun]] at 10:46:54, systemd-oomd killed the agent scopes, and my unsaved edits to a report in this garden were lost with no way to recover them. My config had turned swap files off to avoid E325 prompts when several Neovims open the same page, a prompt Neovim 0.10 and later no longer shows for a running Neovim's swap file.
- ## Where it lives
	- [codekiln/dotfiles#848 · feat(nvim): restore a killed Neovim's unsaved text from its swap file](https://github.com/codekiln/dotfiles/pull/848) adds `lua/config/recover_unsaved.lua` and turns swap files back on, for [codekiln/dotfiles#845 · Neovim loses unsaved buffers when its process is killed (swapfile off)](https://github.com/codekiln/dotfiles/issues/845). Its design weighs swap files against autosave, which would put my half-written text on disk where agents read and commit it.
	- [[nvim/Option/swapfile]] explains the option and how my config answers each swap file.
- ## How it is checked
	- `test/nvim-recover-unsaved.sh` in the dotfiles kills headless Neovims with SIGKILL and checks the restore, a file changed after the kill, a running Neovim's swap file, a swap file with nothing unsaved, the startup notice and a headless Neovim. lefthook runs it when the module or the test changes.
