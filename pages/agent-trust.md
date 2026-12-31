logseq-entity:: [[Logseq/Entity/Software/Project]]
see-also:: [[ghq/root]], [[Claude/Code]], [[Codex/CLI]], [[CursorAI/CLI]], [[GitHub/CoPilot/CLI]]

- # [agent-trust](https://github.com/codekiln/dotfiles/tree/main/chezmoi/dot_config/mise/tasks/agent-trust)
	- Each AI engine I use asks once per folder whether I trust it, before its agent may read, edit and run files there. A worker that hits that question in a new clone or worktree sits there until I answer it, and nobody may answer it but me.
	- My dotfiles install two mise tasks so I answer it once, for a whole folder of repositories:
		- `mise run agent-trust:approve -- <folder>` adds a folder under my [[ghq/root]], at least `<host>/<owner>` deep, to `~/.config/agent-trust/approved-roots`. It asks me to type `yes` at a terminal, so an agent can't run it for me. `--dry-run` prints what it would add and changes nothing. To take a folder back, I delete its line from the file.
		- `mise run agent-trust:check --dir <folder>` says whether an agent may start in a folder: a Git repository or one of its worktrees, inside a folder I approved.
	- Who reads the list today:
		- `tmux:ai-lazyvim --unattended` starts a worker only where the check passes.
		- `tmux:ai-lazyvim` passes Cursor's `--trust` only where the check passes.
	- Written in [[Python]].
	- The rule is the OpenSpec spec [openspec/specs/agent-workspace-trust](https://github.com/codekiln/dotfiles/blob/main/openspec/specs/agent-workspace-trust/spec.md) in [[My/Dotfiles]].
