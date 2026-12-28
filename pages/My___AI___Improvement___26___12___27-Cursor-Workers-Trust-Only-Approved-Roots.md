logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-27 Sun]]
week:: 2026-W52

- ## Situation
	- A managing agent starts each worker with `tmux:ai-lazyvim`, in its own [[tmux]] window, in a clone or linked worktree under the [[ghq]] root. The worker can be [[Claude Code]], [[Codex/CLI]] or [[CursorAI/CLI]], Cursor's terminal agent `cursor-agent`.
	- Each harness asks once per folder whether to trust it. `claude-code:trust-ghq` and `codex:ready` answer that for Claude Code and Codex, and each trusts every repository under the ghq root on its own.
- ## Complication
	- Cursor had no such step: a Cursor worker in every new worktree stopped at *Workspace Trust Required — Do you trust the contents of this directory?* until someone answered. codekiln asked on 2026-12-27 for one owner-authorized policy instead of a prompt per worktree: they approve which roots are trusted once, each harness applies it through its own supported mechanism, and a harness without one stays fail-closed. They also asked that `--force`, `--yolo` and `--approve-mcps` never be used.
	- Cursor's CLI docs now redirect to a different product's docs, so how `cursor-agent` 2026.12.23-045d656 records trust was read from its bundle and observed in a throwaway data folder:
		- Trust is a marker file per folder, `~/.cursor/projects/<path with punctuation as ->/.workspace-trusted`. `--trust` writes it for the launch folder and keeps it for later launches.
		- A marker covers every folder below it, so a subfolder or a worktree inside the repository is covered.
		- Trusting a folder enables its project hooks but not its MCP servers, which get their own approval prompt.
- ## Question
	- How does a Cursor worker start in an approved repository or worktree without the trust prompt, while no harness trusts anything codekiln did not approve?
- ## Answer
	- A harness-neutral policy file, `~/.config/agent-trust/approved-roots`, lists the roots codekiln approved. Only codekiln writes it, with `mise run agent-trust:approve -- <root>`, which needs them to type `yes` at a terminal; an agent can only preview it with `--dry-run`. No dotfiles change writes the file.
	- `agent-trust:check --dir <dir>` passes only a Git repository root, a subfolder of one, or a linked worktree, where the folder, its working tree and its main repository are all inside an approved root, at least `<host>/<owner>` deep. It refuses symlinked paths, submodules, bare repositories, folders in no repository, and every folder when the policy file is missing.
	- The launcher adds Cursor's documented `--trust` only when the check passes. Otherwise Cursor's own prompt decides, as before.
	- The class: an agent harness that trusts folders by where they sit rather than by an owner's explicit, scoped approval, with each harness keeping its own copy of the rule.
	- Gaps per provider, from the change's design:
		- Cursor keys trust lossily, so a marker for `github.com/x/repo` also covers a never-approved `github.com/x-repo`.
		- A Cursor marker covers anything later cloned inside the folder.
		- Cursor's trust enables project hooks.
		- Cursor's MCP approval stays a separate prompt.
		- Cursor has no current first-party documentation of its trust store.
		- Claude Code has no setting for a trusted tree: only a per-folder key in `~/.claude.json`, which stops at the git root.
		- Codex keys a worktree under its main repository's root, and an explicit `untrusted` entry wins.
		- Copilot CLI's trust has not been observed.
- ## Where it lives
	- [dotfiles#1118 Cursor workers trust only owner-approved repositories and worktrees](https://github.com/codekiln/dotfiles/pull/1118), for [dotfiles#1116 Cursor workers stop at a workspace-trust prompt in every new worktree](https://github.com/codekiln/dotfiles/issues/1116): the policy, the check, the approval command, the launcher's Cursor step, and the OpenSpec change whose design records the evidence and the gaps.
	- [dotfiles#1117 Claude Code and Codex adapters trust only owner-approved roots](https://github.com/codekiln/dotfiles/issues/1117): the follow-up that moves the other two adapters onto the same check once codekiln has approved roots.
- ## How it is checked
	- Lefthook runs three tests when the tasks or the launcher change:
		- `test/agent-trust-check.sh` covers the check and the approval against throwaway repositories, including a run with no terminal.
		- `test/tmux-ai-lazyvim-cursor-trust.sh` covers the launcher with a stub `cursor-agent`.
		- `test/cursor-trust-real.sh` runs the real `cursor-agent` with a throwaway data folder, spending no model turn. It covers a first launch, a new worktree, a repeat launch and a refused repository, so a Cursor release that records trust differently fails it.
