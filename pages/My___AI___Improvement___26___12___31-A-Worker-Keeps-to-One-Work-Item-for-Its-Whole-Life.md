logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- A managing agent starts each worker for one work item, such as a GitHub issue, and names four things after it: the tmux window, the worktree folder, the git branch and the AI session (`claude --name`), per [[My/Pref/Dev/Naming/Development-Asset]] and [[My/AI/Rule/Tmux/Window/Name-After-the-Work-Item]]. Finding any one of them finds the rest.
	- Those pages said how to name the four at launch. Nothing said what happens to the names after launch.
- ## Complication
	- On 2026-12-31, in one tmux session, two workers split their names apart.
		- A worker in ghi-173's worktree took on issue 233 and checked out a branch named for 233 in that worktree.
		- A reviewer told to rebase made a new branch at the rebased head instead of moving its own branch there.
	- In both, the window, the folder, the branch and the AI session named different things. None of them could be renamed without breaking the running agent or its pull request.
- ## Question
	- What keeps a worker's window, folder, branch and AI session naming the same work item after launch?
- ## Answer
	- A worker keeps to one work item for its whole life.
		- When it comes across another issue, even a one-line fix, it files that issue and tells its manager, and the manager starts a new worker for it. It never checks out another item's branch in its own worktree.
		- When its branch's head has to move, it points the branch checked out in its worktree at the new head, never a new branch: `git reset --keep <new head>` when the new head already holds its commits, `git rebase <new head>` when its own commits still have to move.
	- The class of mistake: an agent changes what one of its named assets refers to after launch, so the names that should point at one piece of work point at two. Both incidents are instances of it; neither is named in the rule except as its why.
- ## Where it lives
	- [codekiln/logseq-encode-garden#1120 · a worker keeps to one work item for its whole life](https://github.com/codekiln/logseq-encode-garden/pull/1120): the rule, under "A worker keeps to one work item for its whole life" in [[My/Pref/Dev/Naming/Development-Asset]], with links from [[My/AI/Rule/Tmux/Window/Name-After-the-Work-Item]] and [[My/AI/Rule/Dev/Workflow/Git Worktree PR]].
	- [codekiln/logseq-encode-garden#1119 · Rule: a worker keeps to one work item for its whole life](https://github.com/codekiln/logseq-encode-garden/issues/1119): the issue that asked for it.
	- [codekiln/dotfiles#1290 · link the one-work-item rule from tmux-ai-lazyvim](https://github.com/codekiln/dotfiles/pull/1290): a matching line in the `tmux-ai-lazyvim` skill's "Start a new worker" section, so a manager reads the rule before it starts a worker. It closes [codekiln/dotfiles#1289](https://github.com/codekiln/dotfiles/issues/1289).
- ## How it is checked
	- There is no mechanical check yet. A check could compare each worker's branch with its worktree folder and window name and report a mismatch.
