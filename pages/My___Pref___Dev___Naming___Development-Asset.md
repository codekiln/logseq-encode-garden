see-also:: [[My/Principle/Referential-Transparency]], [[My/Pref/Dev/Naming/Development-Asset/Discussion]], [[My/Pref/Naming/Choose-Rare-Words]]

- One naming standard covers every development asset that I or my agents create for a piece of work: the AI session name in [[Claude Code]] or [[Codex/CLI]], the [[tmux/session]] and [[tmux/Window]] names, the git branch, the [[git/worktree]] directory, and the Logseq page about the work when there is one.
- A tool, task, skill or page that lasts past one piece of work is named after a word that is rare across my repositories, per [[My/Pref/Naming/Choose-Rare-Words]].
- # The shape
	- `<id>-<slug>`: an id that names the work item, then a short kebab-case slug that says what the work is about.
		- Work with no tracked item takes the slug alone, such as `tend-dotfiles`.
	- The syntax of the id says which system stores it.
		- | Id | Stored in | Example |
		  | --- | --- | --- |
		  | `ghi-<number>` | a [[GitHub/Issue]] | `ghi-580-one-neovim-per-window` |
		  | `ghpr-<number>` | a [[GitHub/PR]] | `ghpr-581-reuse-the-window-neovim` |
		  | `<KEY>-<number>` | a [[JIRA]] issue | `PROJ-1234-rank-the-sprint-board` |
	- A key in capitals followed by a number, such as `PROJ-1234`, is always a Jira id. A GitHub issue is never `GI-580` or `GH-580`, because that reads as a Jira project named GI or GH.
	- The container scopes the number: the repository for a branch or a worktree, the tmux session for a window.
- # Characters
	- Lowercase ASCII letters, digits and hyphens. A Jira key keeps its capitals, because Jira writes it that way and the capitals mark it as Jira.
	- With those characters alone, one name works unchanged as:
		- a git branch, which cannot hold a space, `~`, `^`, `:`, `?`, `*`, `[`, `\` or `..`;
		- a worktree directory, where a `/` would make a subfolder;
		- a tmux target, where `:` and `.` split `session:window.pane`, as [[tmux/Q/Why does a session name containing a dot break every bare -t target?]] shows;
		- a Logseq page name and its published URL, per [[My/Principle/Referential-Transparency]] and [[My/Pref/Logseq/Namespaces/Should-be/Slugified]];
		- an AI session name, which the tmux window shows.
	- No `/` type prefix such as `docs/` or `fix/`. When the kind of change matters, it goes in the slug: `docs-keyshort-binding-notation`.
- # One name across the assets of one piece of work
	- The window, the AI session, the branch and the worktree carry the same name, so finding any one of them finds the rest.
	- [[Example]] GitHub issue 580 in the dotfiles:
		- tmux session `dotfiles`, window `ghi-580-one-neovim-per-window`
		- `claude --name ghi-580-one-neovim-per-window`
		- branch `ghi-580-one-neovim-per-window`, worktree `worktrees/ghi-580-one-neovim-per-window`
	- The pull request opened from that branch is `ghpr-581` when a link or a reply names it. Work that starts from a pull request, such as answering its review, takes the `ghpr-` name.
	- ## A worker keeps to one work item for its whole life
		- Once a worker launches, its window, worktree folder, branch and AI session name stay on the one work item they name until the worker ends.
		- When the worker comes across another issue, even one a one-line fix would close, it files that issue and tells its manager, and the manager starts a new worker for it. The worker never checks out another item's branch in its own worktree.
		- When its branch's head has to move, the worker keeps the branch checked out in its worktree and points it at the new head. It never makes a new branch.
			- When the new head already holds the worker's commits, such as a pull request head someone else rebased, the worker runs `git fetch` and points its branch there with `git reset --keep <new head>`.
			- When the worker's own commits still have to move, it runs `git rebase <new head>` on that branch.
			- When either command refuses because of uncommitted changes, the worker commits them first.
		- Why: on [[2026-12-31 Thu]], two of my workers split their names apart. A worker in ghi-173's worktree took on issue 233 on a branch named for 233, and a reviewer told to rebase made a new branch at the rebased head. In both, the window, the folder, the branch and the AI session named different things, and I couldn't rename any of them without breaking the running agent or its pull request.
- # Where this is heading
	- A name is a URI centered on a human reader: said aloud, typed from a phone, or written into the garden and published, it points at the same thing.
	- A garden of my AI chats would name each chat page the same way as the session that held it.
- # Related
	- [[My/AI/Rule/How to Communicate Effectively With Me/A pointer carries a link, an id with a slug, and a reason]] asks for an id with a slug in every reference. This page makes the id with a slug the name itself.
	- [[My/Principle/Dispel Ambiguity]], [[My/Pref/Dev/Tool/git/Worktree]], [[My/AI/Rule/Tmux/Window/Name-After-the-Work-Item]]
	- [[My/Pref/Naming/Machine-and-Account-Names-Carry-No-Personal-Identifiers]] covers the names of machines and the accounts on them.
