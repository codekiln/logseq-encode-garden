see-also:: [[My/AI/Rule/Tmux/Window/Max-One-Neovim]], [[My/AI/Rule/Merge-Into-My-Uncommitted-Work-Never-Set-It-Aside]], [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]]

- After an agent changes a file on disk that I may have open, it reloads that file in every [[nvim]] that has it loaded, with `mise run nvim:reload -- <file>...`, and never tells me to reload it. A buffer with unsaved edits is the exception: the agent leaves it for Neovim to merge, per [[My/AI/Rule/Merge-Into-My-Uncommitted-Work-Never-Set-It-Aside]], and says so in one line.
- # Why
	- [[Example]] [[2026-12-20 Sun]]: an agent edited a page in my checkout and told me to reload it in Neovim. I said: "if you update a page, and you have knowledge of my neovim instance, why can't you reload it?"
	- The agent can reach every Neovim I run through its server socket, so a reload it hands me is a chore, never a decision at my level, per [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]].
- # How agents do it
	- Run `mise run nvim:reload -- <file>...`, a global task from my dotfiles, after each change, with every file changed, such as after a fast-forward of `main` in my checkout or a marker flip in today's journal. It prints one line per Neovim buffer it touched and nothing when no Neovim has the files open.
	- The task asks each Neovim socket, under `$XDG_RUNTIME_DIR/nvim.*` and `$TMPDIR`, which listed buffers hold the file, through `nvim --server <socket> --remote-expr`.
		- A buffer with no unsaved changes gets `:checktime` for that buffer, with `'autoread'` on, so it reloads without a prompt. The task types no keys, so nothing lands in text I'm typing in insert mode.
		- A buffer with unsaved changes is left alone. My Neovim config merges the disk version into it the next time Neovim checks the file, and the task prints a line saying so, which the agent passes on to me in one line.
	- Where the task isn't installed, send the same check by hand: `nvim --server <socket> --remote-expr 'execute("checktime <buf>")'` for each unmodified buffer that holds the file.
- # Where it reaches agents
	- My global startup rule quotes this page's first bullet, generated in my dotfiles, so [[Claude Code]], [[Codex/CLI]] and [[GitHub/CoPilot/CLI]] all carry it.
	- Step 7 of [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]] runs the task after fast-forwarding my checkout, and the `ghost-gardener` skill runs it after each edit to today's journal.
