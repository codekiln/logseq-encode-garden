logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- Neovim no longer turns spelling on for Markdown, commit and text buffers; `<leader>us` turns it on for a window, and the `nvim-spell-review` skill turns it on for the length of its scan. The class: a default that flags so much it hides the real findings.
- ## Why
	- On 2026-12-18: "Make it clear that I would actually like spellchecking if it worked intelligently, but there are way, way too many false positives for this to be useful to me. Basically every technology is a spelling mistake."
- ## Where it lives
	- [dotfiles#576 start Neovim with spell checking off](https://github.com/codekiln/dotfiles/pull/576) deletes LazyVim's `lazyvim_wrap_spell` group and updates the skill, for [dotfiles#573](https://github.com/codekiln/dotfiles/issues/573).
- ## How it is checked
	- No test yet; the OpenSpec change `nvim-spell-off-by-default` holds the spec.
