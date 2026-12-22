logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- Each of the day's priorities gets a general-purpose managing agent in its own [[tmux]] session: [[Claude Code]] running Claude Opus 5.5 on the left of window 0, [[LazyVim]] on the right. The manager is the point of contact for that priority, starts a worker in a new window of its session with the same layout, and closes the window when the work is done.
	- Window 0 of each session holds its manager, whether that is Claude or another agent harness, and `mise run tmux:check-managers` names any session without one.
	- One more manager holds the `gardens` session and answers my questions as question pages in this garden. A journal manager above them logs what they do.
- ## Why
	- [[Person/codekiln]] at 08:15 ET: "every priority should have a managing agent in Claude Opus 5.5. The managing agent should be on the left in the tmux window, and neovim should be on the right in the tmux window. Pretty much that's going to be the pattern throughout the day. There should never be more than one neovim instance per tmux window. If I ask any of the managers to create a worker, I expect them to create a new window in their tmux session following the same pattern."
	- At 09:40 ET: "Can you make sure that we have this kind of invariant where Every tmux session has a managing agent that's general purpose. Then that managing agent can create tmux windows for tasks and clean them up later."
	- At 09:45 ET, relayed by my journal manager: every session converges on window 0 holding the managing agent, "whether that's Claude or any other agentic system".
- ## Where it lives
	- The `tmux-ai-lazyvim` skill and the global mise task `tmux:ai-lazyvim` in my dotfiles start a Claude session with LazyVim beside it.
	- [[My/AI/Rule/Tmux/Window/Max-One-Neovim]] keeps one Neovim per window, and `mise run tmux:show-page` reuses the window's Neovim.
	- [gardens-manager's first question, logseq-encode-garden#750](https://github.com/codekiln/logseq-encode-garden/pull/750), is an example of a manager's answer landing in this garden.
	- [dotfiles#624 window 0 holds each session's managing agent, in any harness](https://github.com/codekiln/dotfiles/pull/624) adds `--manager` and `--agent` to `tmux:ai-lazyvim` and the `tmux:check-managers` task, and updates the `tmux-ai-lazyvim` skill.
	- [dotfiles#604 declare the day's tmux sessions in a file](https://github.com/codekiln/dotfiles/issues/604) stays open for the rest of the pattern; #624 is its first step.
	- [logseq-encode-garden#802 where the tmux standard and the learning loop live, and a PARA session decision](https://github.com/codekiln/logseq-encode-garden/pull/802) made this layout the default for every agent in tmux, a manager in window 0 included, in [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]], which until then applied only when I named the workflow.
- ## How it is checked
	- `mise run tmux:check-managers` exits 1 and names each session whose window 0 holds no agent. `test/tmux-ai-lazyvim-manager-window.sh` in my dotfiles checks that `--manager` puts the agent in window 0.
	- No check yet compares the sessions against the day's priorities; dotfiles#604 would.
