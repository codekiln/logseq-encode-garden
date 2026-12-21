logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- No `pkill`, `pgrep` or `killall` in the dotfiles may put an option after its first pattern, and no test may run `pkill` or `killall` without a parent, group, session or pidfile scope. A check refuses either on every commit. The class is a signal command that reaches processes it wasn't meant to, because macOS reads a later option as another pattern, or because a test matches by name alone.
- ## Why
	- At 14:34:54, 14:44:01 and 15:05:04 UTC on 2026-12-21, every agent session's shells died at the same moment and their message listeners were orphaned. One test line ran `pkill` with `-P` after its pattern. On a Mac that signalled every process whose command line holds "-P", and every Claude Code shell runs `pwd -P`.
- ## Where it lives
	- [codekiln/dotfiles#909 Signal commands keep every option before the first pattern](https://github.com/codekiln/dotfiles/pull/909) fixes the test line and adds the check, for [codekiln/dotfiles#908](https://github.com/codekiln/dotfiles/issues/908).
- ## How it is checked
	- `test/check-signal-commands.sh` runs from the dotfiles' pre-commit hook on every commit. `test/signal-commands-check.sh` runs it against fixtures that must fail and fixtures that must pass.
