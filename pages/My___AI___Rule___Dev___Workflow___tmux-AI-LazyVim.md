see-also:: [[My/AI/Rule/Dev/Workflow/Git Worktree PR/Tmux]], [[nvim/Plugin/sidekick.nvim]], [[LazyVim/Tutorial/Use Claude Code from Neovim with sidekick.nvim]]

- Every agent I run in [[tmux]] starts like this, whether or not I name the workflow. A new session starts with its managing agent in window 0 in this layout, and the manager starts each worker in a new window the same way.
- # The window
	- One [[tmux/session]] per area of work, and one agent per [[tmux/Window]], with the window named for the agent, as [[My/AI/Rule/Dev/Workflow/Git Worktree PR/Tmux]] says.
	- The managing agent in window 0 of the computer's primary-garden session is its main manager, which wakes the other agents when usage comes back after a limit, per [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]].
	- The left [[tmux/Pane]] runs [[Claude Code]]: `claude --chrome --name <name> --permission-mode auto`, with the window's name as the session name.
	- The right pane runs [[LazyVim]] in the same directory, open on the file the worker's job is about: the page it is writing, the spec it is changing, the source file it is fixing.
		- That LazyVim is the window's only Neovim, per [[My/AI/Rule/Tmux/Window/Max-One-Neovim]].
	- [[nvim/Plugin/sidekick.nvim]] in that LazyVim is attached to the Claude session in the left pane, so the `<leader>a` keys send to that worker and no other.
- # Why
	- I follow a worker by reading the file it changes, and I talk to it from that file. With LazyVim beside the worker, I can send it a line or a selection without picking its session out of every Claude session on the machine.
	- A worker in print mode shows nothing until it ends, so neither I nor its manager can steer it. [[My/AI/Rule/Dev/Workflow/Visible-and-Steerable-Workers]] records that trade-off and its memory cost.
- # How agents do it
	- The global mise task `tmux:ai-lazyvim` in my dotfiles opens the window, attaches sidekick.nvim, and prints the attached session: [chezmoi/dot_config/mise/tasks/tmux/executable_ai-lazyvim](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/mise/tasks/tmux/executable_ai-lazyvim).
	- The global skill `tmux-ai-lazyvim` tells agents when and how to run it: [chezmoi/dot_aiglobal/dot_rulesync/skills/tmux-ai-lazyvim/SKILL.md](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_aiglobal/dot_rulesync/skills/tmux-ai-lazyvim/SKILL.md).
	- `mise run tmux:ai-lazyvim -- --pane <pane>` adds the LazyVim pane to a worker window that already runs Claude.
