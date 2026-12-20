logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- The bare-reference `Stop` hook in Claude Code and Codex now also catches a Markdown link whose text is only an id, such as `[#1195](…)`, `[PR #1195](…)`, `[owner/repo#12](…)` or a commit SHA. It asks the agent once to add a short title to the link text. A link such as `[#1195 · start the book](…)` passes.
- ## Why
	- On [[2026-12-19 Sat]], before the gardener manager filed the issue at 19:23, I wrote: "reminder about my need for slugs. I don't memorize issue numbers." and "i already provisded you with some feedback about this notation. Waht can we do to improve the process?" The hook blanked every link before its checks ran, so an agent could satisfy it with a link that still showed me only a number. [[My/AI/Rule/How to Communicate Effectively With Me/A pointer carries a link, an id with a slug, and a reason]] asks for the slug.
- ## Where it lives
	- [codekiln/dotfiles#805 · Flag a link whose text is only an id in the bare-reference hook](https://github.com/codekiln/dotfiles/pull/805) changes `check-bare-references`, which the hook runs, and its OpenSpec spec `bare-reference-check`.
	- [codekiln/dotfiles#803 · Bare-reference hook passes a link whose text is only an id](https://github.com/codekiln/dotfiles/issues/803) lists the link forms the hook now catches.
- ## How it is checked
	- `test/check-bare-references.sh` in the dotfiles feeds the script each id-only form, inline and reference-style, and links with a title, and checks that the hook's reason asks for a title. It runs in the dotfiles' pre-commit hooks.
