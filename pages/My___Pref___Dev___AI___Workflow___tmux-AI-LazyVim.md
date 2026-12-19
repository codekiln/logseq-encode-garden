see-also:: [[My/AI/Rule/Dev/Workflow/Git Worktree PR/Tmux]], [[nvim/Plugin/sidekick.nvim]], [[LazyVim/Tutorial/Use Claude Code from Neovim with sidekick.nvim]]

- When I name the workflow "tmux AI lazyvim", a managing agent starts each worker like this. It is my default for workers for now.
- # The window
	- One [[tmux/session]] per area of work, and one agent per [[tmux/Window]], with the window named for the agent, as [[My/AI/Rule/Dev/Workflow/Git Worktree PR/Tmux]] says.
	- The left [[tmux/Pane]] runs [[Claude Code]]: `claude --chrome --name <name> --permission-mode auto`, with the window's name as the session name.
	- The right pane runs [[LazyVim]] in the same directory, open on the file the worker's job is about: the page it is writing, the spec it is changing, the source file it is fixing.
		- That LazyVim is the window's only Neovim, per [[My/AI/Rule/Tmux/Window/Max-One-Neovim]].
	- [[nvim/Plugin/sidekick.nvim]] in that LazyVim is attached to the Claude session in the left pane, so the `<leader>a` keys send to that worker and no other.
- # Why
	- I follow a worker by reading the file it changes, and I talk to it from that file. With LazyVim beside the worker, I can send it a line or a selection without picking its session out of every Claude session on the machine.
	- A worker in print mode shows nothing until it ends, so neither I nor its manager can steer it. [[My/Pref/Dev/AI/Workflow/Visible-and-Steerable-Workers]] records that trade-off and its memory cost.
- # How agents do it
	- The global mise task `tmux:ai-lazyvim` in my dotfiles opens the window, attaches sidekick.nvim, and prints the attached session: [chezmoi/dot_config/mise/tasks/tmux/executable_ai-lazyvim](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/mise/tasks/tmux/executable_ai-lazyvim).
	- The global skill `tmux-ai-lazyvim` tells agents when and how to run it: [chezmoi/dot_aiglobal/dot_rulesync/skills/tmux-ai-lazyvim/SKILL.md](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_aiglobal/dot_rulesync/skills/tmux-ai-lazyvim/SKILL.md).
	- `mise run tmux:ai-lazyvim -- --pane <pane>` adds the LazyVim pane to a worker window that already runs Claude.
