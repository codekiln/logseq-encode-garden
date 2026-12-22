logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- An agent writing a dotfiles test that sets `HOME` or any `XDG_*_HOME` variable to a sandbox folder must source `test/lib/pin-mise-dirs.sh`, which now stops real mise from reading `~/.config/mise/config.toml` or any other mise config in the real home and the folders above it, and trusts the checkout's own `mise.toml`; a check refuses the commit otherwise. A bash mise task that macOS runs may not use `mapfile` or `readarray` unless it says `# Linux only: <why>`. The class: tests and tasks that pass where they were written and fail unseen on the other platform.
- ## Why
	- [#905](https://github.com/codekiln/dotfiles/pull/905) found 22 tests that failed on `main`, eight of them on the same mise config search, and eight more that the hook ran failed on macOS on bash 4 and GNU-only code. The dot-manager brief for [codekiln/dotfiles#902](https://github.com/codekiln/dotfiles/issues/902) asked to fix each cause once, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]].
- ## Where it lives
	- [codekiln/dotfiles#907 turn the 22 waiting tests green](https://github.com/codekiln/dotfiles/pull/907) extends the helper and `test/check-tests-pin-mise-dirs.sh`, adds `test/check-mise-tasks-bash32-builtins.sh` and `test/by-hand/` for tests that need a person, and empties `test/not-yet-in-hooks.txt`.
- ## How it is checked
	- Both checks run from the dotfiles pre-commit hook, as do the 28 tests this change turned green.
