logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- When an agent adds LazyVim to a window with `mise run tmux:ai-lazyvim -- --pane <agent pane>` and the window has no Neovim, the task starts Neovim in the window's idle shell pane. It splits a new pane only when the window has no other pane, and when the other pane runs a program, such as lazygit, it stops and names that pane. The window ends with two panes.
	- A test checks every flag the `tmux-ai-lazyvim` skill names against its task, so the skill can't name a flag the task dropped, as it did with `--marksman`.
- ## Why
	- On [[2026-12-19 Sat]], after `--pane` split a third pane beside an idle shell that had run my Neovim and then lazygit, I wrote: "you have created three vertical panes in this window, but I expect two: neovim on the right and AI on the left."
	- The same agent passed `--marksman` from an older copy of the skill, and mise refused it with "unexpected word: --marksman".
- ## Where it lives
	- [dotfiles#806 fix(tmux): ai-lazyvim --pane starts Neovim in an idle pane instead of a third](https://github.com/codekiln/dotfiles/pull/806) changes the task and the skill and adds both tests, for [dotfiles#804 tmux:ai-lazyvim --pane adds a third pane, and the skill names a --marksman flag the task lacks](https://github.com/codekiln/dotfiles/issues/804).
	- [dotfiles#794 Marksman back on in agent Neovims](https://github.com/codekiln/dotfiles/pull/794) removed `--marksman` from the task and the skill on purpose; it stays removed.
	- [[My/AI/Rule/Tmux/Window/Max-One-Neovim]] and [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]] describe the two-pane window.
- ## How it is checked
	- `test/tmux-ai-lazyvim-pane-reuse.sh` in the dotfiles runs the task on a private tmux server beside an idle shell, a busy pane and no pane, and checks each window ends with two panes. Run against the task before the fix, it fails with three panes.
	- `test/tmux-ai-lazyvim-skill-flags.sh` fails on the skill from before #794, naming `--marksman`. Both run as pre-commit hooks.
