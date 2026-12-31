see-also:: [[My/AI/Rule/Tmux/Window/Max-One-Neovim]], [[My/AI/Rule/Dev/Workflow/Git Worktree PR/Tmux]]

- An agent names its [[tmux/Window]] `<id>-<slug>`, per [[My/Pref/Dev/Naming/Development-Asset]], and gives its AI session, its branch and its worktree the same name.
	- `ghi-580-one-neovim-per-window` for GitHub issue 580, `ghpr-581-reuse-the-window-neovim` for GitHub pull request 581, `PROJ-1234-rank-the-sprint-board` for Jira issue PROJ-1234.
	- A window with no tracked item takes the slug alone, such as `tend-dotfiles`.
- The window keeps that name for the worker's whole life, because the worker stays on that one work item: it files any other issue and tells its manager, and it points its own branch at a new head rather than making a new branch, per [[My/Pref/Dev/Naming/Development-Asset]] under "A worker keeps to one work item for its whole life".
- Never `GI-580` or `GH-580` for a GitHub item. A key in capitals followed by a number is a Jira id.
