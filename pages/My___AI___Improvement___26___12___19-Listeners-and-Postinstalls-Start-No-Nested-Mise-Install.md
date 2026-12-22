logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- Tool postinstalls run their scripts directly, and agents start `msg:wait` with `MISE_AUTO_INSTALL=false`, so neither starts a nested mise install that waits on the install lock and queues every later mise command behind it. The class: a background command that can hold a lock the foreground needs.
- ## Why
	- [dotfiles#772 a mise postinstall that calls mise run waits forever on the install lock](https://github.com/codekiln/dotfiles/issues/772), 2026-12-19: on macOS a pre-commit hook's `mise run` waited forever behind a postinstall's nested `mise run`.
- ## Where it lives
	- [dotfiles#777 postinstalls and msg:wait listeners start no nested mise install](https://github.com/codekiln/dotfiles/pull/777), for [dotfiles#772](https://github.com/codekiln/dotfiles/issues/772), with the `message-another-agent-session` and `tmux-ai-lazyvim` skills.
- ## How it is checked
	- `test/mise-postinstall-no-nested-mise-run.sh` in the dotfiles.
