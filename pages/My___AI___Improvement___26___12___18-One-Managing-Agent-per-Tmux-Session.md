logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- Each of the day's priorities gets a general-purpose managing agent in its own [[tmux]] session: [[Claude Code]] running Claude Opus 5.5 on the left of window 0, [[LazyVim]] on the right. The manager is the point of contact for that priority, starts a worker in a new window of its session with the same layout, and closes the window when the work is done.
	- One more manager holds the `gardens` session and answers my questions as question pages in this garden. A journal manager above them logs what they do.
- ## Why
	- [[Person/codekiln]] at 08:15 ET: "every priority should have a managing agent in Claude Opus 5.5. The managing agent should be on the left in the tmux window, and neovim should be on the right in the tmux window. Pretty much that's going to be the pattern throughout the day. There should never be more than one neovim instance per tmux window. If I ask any of the managers to create a worker, I expect them to create a new window in their tmux session following the same pattern."
	- This morning: "Can you make sure that we have this kind of invariant where Every tmux session has a managing agent that's general purpose. Then that managing agent can create tmux windows for tasks and clean them up later."
- ## Where it lives
	- The `tmux-ai-lazyvim` skill and the global mise task `tmux:ai-lazyvim` in my dotfiles start a Claude session with LazyVim beside it.
	- [[My/AI/Rule/Tmux/Window/Max-One-Neovim]] keeps one Neovim per window, and `mise run tmux:show-page` reuses the window's Neovim.
	- [gardens-manager's first question, logseq-encode-garden#750](https://github.com/codekiln/logseq-encode-garden/pull/750), is an example of a manager's answer landing in this garden.
	- No rule page records the pattern yet. [dotfiles#604](https://github.com/codekiln/dotfiles/issues/604) is the idea of declaring the day's sessions in a file.
- ## How it is checked
	- No mechanical check yet. dotfiles#604 would make the sessions checkable against a file.
