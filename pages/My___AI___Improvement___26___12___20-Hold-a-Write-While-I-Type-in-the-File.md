logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- Before an agent writes a file I may have open, it runs `mise run nvim:idle -- <file>...`. While I'm typing in that file or moving around it in any Neovim, the agent holds its change, and the task posts a notice in that Neovim naming the file and who is waiting. Fast-forwarding my checkout and the `ghost-gardener` skill's journal edits run the same check.
- ## Why
	- [[2026-12-20 Sun]] ~08:20: an agent saw that my buffer of [[lsg/Log/26/12/20-Sun]] had no unsaved changes, appended two lines to the file and ran `nvim:reload` while I was writing in it. I said: "all of a sudden the page just went nuts for a second and i thought i lost my work." Later that morning a second agent fast-forwarded my checkout, merged into my uncommitted journal and reloaded it, again likely while I was writing.
	- Then I added: "i think we might need to think about the user experience for merging changes in. ideally, it would be just as seamless as if two people are typing in the same document in google docs in slightly different areas. but in practice, it's likely that bigger changes will need to be introduced by another actor (agent) at some other point. and when that happens, I think we might need some kind of 'file merge request' notification where I could finish my thought then schedule that huge change."
	- An unsaved-edits check says nothing about whether I'm writing, since a `:w` a second ago leaves none. And Neovim's `'autoread'` reloads a buffer the moment its file changes, so the check has to come before the write.
- ## Where it lives
	- [[My/AI/Rule/Reload-My-Neovim-After-You-Change-a-File]] adds the check before the write; step 7 of [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]] runs it before the fast-forward, and the `ghost-gardener` skill before each journal edit.
	- [dotfiles#815 Hold an agent's write while codekiln types in the file](https://github.com/codekiln/dotfiles/pull/815) adds the `nvim:idle` task, the `b:codekiln_active_at` autocommand in my LazyVim config, and the rule's updated quote in my global startup rule, for [dotfiles#813 nvim:idle guard before agent writes](https://github.com/codekiln/dotfiles/issues/813).
	- The file merge request is the follow-up: [dotfiles#814 File merge request](https://github.com/codekiln/dotfiles/issues/814).
	- [logseq-encode-garden#864 Hold an agent's write while codekiln types in the file](https://github.com/codekiln/logseq-encode-garden/pull/864) adds the `nvim:idle` step to the reload rule, step 7 and `ghost-gardener`, and this page.
- ## How it is checked
	- `test/nvim-idle.sh` in the dotfiles, run by lefthook, starts a headless Neovim and checks that an untouched file counts as idle, that a just-saved edit and Insert mode count as busy with a single notice, and that `--wait` returns once I leave Insert mode.
	- No check yet makes sure an agent runs the task before it writes. The rule and the skills are the only guard.
