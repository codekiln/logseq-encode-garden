logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- Each section of my global startup rule that restates a rule page in this garden now quotes that page's first bullet, and a check fails when the two differ. A rule is written once, on its page, and reaches [[Claude Code]], [[Codex/CLI]] and [[GitHub/CoPilot/CLI]] on the next tend.
	- The rule pages whose first bullet didn't state the whole rule now do: [[My/AI/Rule/Tmux/Window/Max-One-Neovim]], [[My/AI/Rule/How to Communicate Effectively With Me/A pointer carries a link, an id with a slug, and a reason]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]] and [[My/AI/Rule/Managers-Hand-Work-to-Workers]].
- ## Why
	- The audit [[My/AI/Agent/Fleet/Explanation/Where-the-Tmux-Standard-and-the-Learning-Loop-Live]] found each garden rule paraphrased in the startup rule, so most lessons were written twice and changed in two pull requests, and the copies wandered from their pages.
- ## Where it lives
	- [dotfiles#748 Generate overview.md's garden-rule sections from their pages](https://github.com/codekiln/dotfiles/pull/748) adds `scripts/overview-garden-sections`, the `rules:garden-sections` mise task and a regenerate step in `tend-dotfiles-update`, for [dotfiles#728 Generate overview.md's garden-rule sections from the garden pages they name](https://github.com/codekiln/dotfiles/issues/728).
	- [logseq-encode-garden#807 Lead four rule pages with the whole rule](https://github.com/codekiln/logseq-encode-garden/pull/807) changed the first bullets of four pages; this page's pull request changes the fifth.
	- [logseq-encode-garden#808 Lead the Managers page with where a lesson goes](https://github.com/codekiln/logseq-encode-garden/pull/808) is this page's pull request: it changes the fifth first bullet, on [[My/AI/Rule/Managers-Hand-Work-to-Workers]].
- ## How it is checked
	- A pre-commit job in the dotfiles runs `scripts/overview-garden-sections --check` when the startup rule or the script changes, and fails when a section differs from its page's first bullet on this garden's `origin/main`.
	- `test/overview-garden-sections.sh` checks the generator against a fixture garden.
