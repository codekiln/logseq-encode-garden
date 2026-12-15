see-also:: [[My/Pref/Dev/mise/Tasks]], [[My/AI/Rule/Work in ghq repos]]

- # First-time setup of my repositories
	- Every repository of mine is set up for work with one command, `mise run setup`, whether the checkout is a fresh clone, a new worktree, or an old clone that has drifted.
	- ## `mise run setup`
		- Safe to run any number of times. It does, in order:
			- `mise install` — the tools the repository pins in `mise.toml`.
			- `lefthook install` — the Git hooks in `lefthook.yml`.
			- `rulesync generate` — when the repository has a `rulesync.jsonc`, so every AI tool's config matches `.rulesync/`.
			- Then the repository's own steps, such as `cargo fetch` or an OpenSpec setup.
		- A [[mise/Task/File]] at `mise-tasks/setup` (or `.mise/tasks/setup`), per [[My/Pref/Dev/mise/Tasks]].
		- `README.md` and `AGENTS.md` both say: "First-time setup: `mise run setup`".
	- ## The Git hooks install themselves
		- `mise.toml` has `[hooks] enter = "lefthook install"`, so the hooks are in place as soon as a shell enters the repository, in a new worktree too.
		- `rulesync generate` is too slow to run on every `cd`, so it stays in `mise run setup`.
	- ## Generated AI config can't drift
		- In a repository that commits its [[rulesync]] output, a pre-commit hook runs `mise run rulesync:check`. It fails when the generated files differ from what `.rulesync/` generates, or when generated files sit untracked.
		- In a repository that gitignores the output, `post-checkout` and `post-merge` hooks run `rulesync generate`, as [[Person/codekiln/GitHub/logseq-gardener]] does.
	- ## Why
		- On [[2026-12-14 Mon]] the encode garden had nine generated skill folders under `.github/skills/` that had never been committed, and my dotfiles had never had `rulesync generate` run by an agent. Nothing told a new checkout what it needed, and nothing noticed the drift.
