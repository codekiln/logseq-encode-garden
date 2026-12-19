growth-stage:: Seedling
planted:: [[2026-12-18 Fri]]
see-also:: [[My/Pref/Dev/AI/Workflow/tmux-AI-LazyVim]], [[My/AI/Rule/Managers-Hand-Work-to-Workers]], [[My/AI/Rule/Dev/Workflow/Git Worktree PR/Tmux]]

- **Seedling, tentative.** An idea I have just started, rough and unrefined, in the sense of the growth stages on [[Person/Maggie Appleton/Garden]] ([[Design/Report/26/12/Design-Survey-of-maggieappleton-com]] quotes her definitions). This is a preference I lean toward, not a rule. I hold it with low confidence, from one example, and expect it to change as I use it.
- # An agent worker runs where I can watch it and steer it
	- A managing agent starts each worker as an interactive session in its own [[tmux/Window]], in the layout on [[My/Pref/Dev/AI/Workflow/tmux-AI-LazyVim]]: the agent on the left, [[LazyVim]] on the right on the file the job is about, and [[nvim/Plugin/sidekick.nvim]] linking them.
	- It does not start a worker in print mode, such as `claude -p`, `codex exec`, `copilot -p` or `cursor-agent -p`, where the window shows nothing until the run ends.
- # What I gain
	- I can watch what the worker is doing while it does it, not after.
	- I can step in: answer its question, correct a wrong turn, or stop it before it spends an hour on the wrong thing.
	- The managing agent can steer it too, with `SendMessage` or `mise run msg:send`, instead of waiting for a final report it cannot change.
- # What it costs
	- An interactive agent and a LazyVim per worker take more memory than a print-mode process. I accept that.
	- When `mise run update` prunes the CLI a worker runs from, the evidence comes from the worker's own `mise run update` log and the agent's native transcript, which the launcher records in the work log, not from a teed print-mode stdout.
- # Examples
	- ## Dotfiles maintenance workers, the first one
		- `tend-dotfiles` started its workers in print mode, a choice [codekiln/dotfiles#122 · tend-dotfiles still updates the computer when it closes no issue](https://github.com/codekiln/dotfiles/pull/122) brought in as a side change and never weighed. [codekiln/dotfiles#694 · Start dotfiles maintenance workers in the tmux-ai-lazyvim layout, not print mode](https://github.com/codekiln/dotfiles/issues/694) moves them to the layout above.
		- [[My Note]] [[2026-12-18 Fri]]
			- what bugs me about it is that it's a new tmux window, but I can't see what's going on. of course, it's taking up less memory, so that's good. but if there are any issues or anything, nobody can really intervene or course correct. ... I want the agent on the left, the nvim on the right, with a connection between them.
	- This preference would lose ground if workers rarely needed a correction and the memory began to crowd out other work.
