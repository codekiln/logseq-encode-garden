see-also:: [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]]

- Pull requests are for work done asynchronously. When you and I are working on a page together right now, with me reading it in [[nvim]] and asking for changes, edit the file in my checkout directly: no worktree, no pull request, no merge.
- [[My Note]] [[2026-12-14 Mon]]
	- An agent proposed a pull request for a one-line rewording on a page we were editing together. I only ever want pull requests for things that are meant to be done async. When we're working on a page together, that's the point of our collaboration.
- # How
	- Before writing, check my Neovim instances over their RPC sockets (`$XDG_RUNTIME_DIR/nvim.*`) for an unsaved buffer of that file. If one has unsaved changes, stop and tell me.
	- Write the file, then run `checktime` in those instances so the buffer reloads.
	- Leave the change uncommitted, like my own edits, until I ask for a commit.
- # When this doesn't apply
	- Work delegated to a subagent or worker, or a queue run while I'm not watching, still follows [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]].
