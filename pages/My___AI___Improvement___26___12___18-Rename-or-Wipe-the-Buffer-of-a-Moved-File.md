logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- After renaming a file the window's Neovim has open, an agent renames the buffer over `--remote-expr`, so one buffer remains under the new name; after deleting one, it wipes the buffer. A buffer with unsaved changes is left alone. The class: file operations that leave my editor pointing at paths that no longer exist.
- ## Why
	- On 2026-12-18: "When an agent renamed a file I had open, I ended up with two buffers in Neovim, one under the old name and one under the new. I want one buffer, under the new name."
- ## Where it lives
	- [logseq-encode-garden#736 wipe the buffer of a renamed or deleted file](https://github.com/codekiln/logseq-encode-garden/pull/736) and [logseq-encode-garden#743 rename the buffer along with a renamed file](https://github.com/codekiln/logseq-encode-garden/pull/743) change [[My/AI/Rule/Tmux/Window/Max-One-Neovim]].
- ## How it is checked
	- No mechanical check; the Lua was tested by hand.
