tags:: [[CLI/Tool]], [[TUI]]
logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Person/Jesse Duffield]]
see-also:: [[Lazydocker]]

- # [Lazygit](https://github.com/jesseduffield/lazygit)
	- [[GitHub/Star]]s: 79,993 as of [[2026-07-04 Sat]]
	- A delightful alternative to something like the GitHub Desktop application, and it runs inside the terminal.
	- You can run it directly, by going to any directory managed by git and running `lazygit`. Or you can run it inside Neovim where it can be started with `Space G G`.
	- You hop between the different panes using `Tab`. In the Files pane, you select files for staging using `Space`, and then you can create a new commit using `c`. You can see all the commands available using `?`.
	- **Open selected file from commit history in editor** #card
	  card-last-interval:: 33.64
	  card-repeats:: 4
	  card-ease-factor:: 2.9
	  card-next-schedule:: 2026-07-27T21:23:33.391Z
	  card-last-reviewed:: 2026-06-24T06:23:33.392Z
	  card-last-score:: 5
		- Shortcut: `e`
		- Context: In the commit history patch view, select a file and press `e` to open it in `$VISUAL` or `$EDITOR` (for example, `vim`).
- # Versions
	- [[Lazygit/v/0/69/0]]: staged and unstaged files in separate sections, and a narrower whole git graph by default
- # Options
	- [[Lazygit/Option/gui.separateStagedAndUnstagedFiles]]
	- [[Lazygit/Option/git.log.wholeGraphBranches]]
- Installation