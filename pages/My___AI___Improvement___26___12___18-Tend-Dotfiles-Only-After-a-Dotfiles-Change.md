logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- An agent runs the `tend-dotfiles` finish only after a change that touches the dotfiles; a garden-only change ends at step 7 of [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]]. The class: a full machine update triggered by changes it can't affect.
- ## Why
	- On 2026-12-18 the old rule meant six full machine updates in one morning for garden-only pull requests, each adding only a history line, and I chose to run it only for dotfiles changes.
- ## Where it lives
	- [logseq-encode-garden#746 run tend-dotfiles only for dotfiles changes](https://github.com/codekiln/logseq-encode-garden/pull/746) changes the workflow pages, the garden's overview and the `ghost-gardener` skill.
	- [dotfiles#594 tend-dotfiles finish only for dotfiles changes](https://github.com/codekiln/dotfiles/pull/594) changes the global rule, for [dotfiles#593](https://github.com/codekiln/dotfiles/issues/593).
- ## How it is checked
	- No mechanical check.
