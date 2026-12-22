logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- After an agent changes a file I may have open, it reloads the file in every Neovim that has it loaded with `mise run nvim:reload -- <file>...`, and leaves a buffer with unsaved edits to Neovim's merge. It no longer tells me to reload.
- ## Why
	- [[2026-12-20 Sun]], after an agent edited a page in my checkout and told me to reload it in Neovim: "if you update a page, and you have knowledge of my neovim instance, why can't you reload it?"
	- Every Neovim I run listens on a server socket the agent can reach, so the reload is a chore it can do without typing a key into my editor.
- ## Where it lives
	- [[My/AI/Rule/Reload-My-Neovim-After-You-Change-a-File]] states the rule; [[My/AI/Rule/Tmux/Window/Max-One-Neovim]], [[My/AI/Rule/Merge-Into-My-Uncommitted-Work-Never-Set-It-Aside]] and step 7 of [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]] link to it, and the `ghost-gardener` skill runs the task after each journal edit.
	- [dotfiles#812 Reload a changed file in codekiln's Neovims with nvim:reload](https://github.com/codekiln/dotfiles/pull/812) adds the task, a section of my global startup rule quoting the rule page, and the reload step in the `knowledge-garden-change-end-to-end` skill, for [dotfiles#811](https://github.com/codekiln/dotfiles/issues/811).
	- [logseq-encode-garden#860 Reload a changed file in codekiln's Neovims instead of asking them to](https://github.com/codekiln/logseq-encode-garden/pull/860) adds the rule, the `ghost-gardener` step and this page.
- ## How it is checked
	- `test/nvim-reload.sh` in the dotfiles, run by lefthook, starts a headless Neovim and checks that a clean buffer reloads, a buffer with unsaved edits keeps them, and a file no Neovim has open prints nothing.
	- The dotfiles' `overview-garden-sections` pre-commit check fails when the startup rule's section differs from the rule page's first bullet.
