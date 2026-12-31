logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-30 Wed]]
week:: 2026-W53

- ## Situation
	- A managing agent starts each worker with `tmux:ai-lazyvim`, which opens a tmux window with the agent on the left and LazyVim on the right, per [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]]. The manager names the folder the worker starts in and the work log it keeps.
	- Each harness asks once before it works in a folder it hasn't been told to trust: [[Claude Code]], [[Codex/CLI]], [[GitHub/CoPilot/CLI]] and [[CursorAI/CLI]] each keep their own record of trusted folders. Only I answer that prompt.
	- I approve the roots agents may trust with `agent-trust:approve` in my dotfiles, and `agent-trust:check` says whether a folder lies inside one.
- ## Complication
	- On 2026-12-30 a manager started a read-only maintenance worker in its log folder, `~/.local/state/agent-worklogs`. The brief and the report belonged there; the work didn't. Claude Code asked whether to trust that folder, and the worker waited before its first turn.
	- The launcher already reported the waiting prompt after the window opened, but by then a window, an agent and its memory were spent, and nothing had looked at the folder before launch.
- ## Question
	- How does an agent choose a folder before launch, so a worker never starts where its harness will stop and wait for me?
- ## Answer
	- Before it creates a worktree or opens a window, `tmux:ai-lazyvim` asks `agent-workspace:plan`. The plan takes the kind of work, the repository or folder, the log or report path, the harness, and whether anyone will watch the start, and answers with the folder to start in, a refusal that says why and what to do instead, or a list of read-only commands to run with no agent.
	- The folder that holds a worker's log or report is never its working folder.
	- A worker nobody watches starts only in a repository or worktree inside a root I approved, where its harness won't ask first. A new trust decision stays mine: the plan reads each harness's trust record and changes none of them.
	- A worker I watch starts as before, and I answer its harness's prompt.
	- The class of mistake: an agent chooses where another agent runs by judgment, and the launch finds out the choice was wrong only after it stops. Where a worker runs is now decided by a tested program in every launch, for every harness.
- ## Where it lives
	- [codekiln/dotfiles#1251 · Check a worker's folder before launch, so no agent stops at a folder-trust prompt](https://github.com/codekiln/dotfiles/pull/1251): the plan task, the launcher's `--task` and `--unattended`, the tests, and the `tmux-ai-lazyvim` skill's new paragraph.
	- [codekiln/dotfiles#1243 · Ratchet agent workspace placement into deterministic launch preflight](https://github.com/codekiln/dotfiles/issues/1243): the issue I asked for.
	- [codekiln/dotfiles#1246 · Move claude-code:trust-ghq and codex:ready onto the approved agent-trust roots](https://github.com/codekiln/dotfiles/issues/1246): the follow-up that would make attended starts use the same roots, which narrows trust and waits for my decision.
- ## How it is checked
	- `test/agent-workspace-plan.sh` in my dotfiles runs the plan against throwaway repositories: the log folder, an approved repository and worktree, a third-party clone, a symlink escape, an unrelated repository, a root nobody approved, an output path out of scope, and read-only work with no repository.
	- `test/tmux-ai-lazyvim-workspace-preflight.sh` runs the launcher with stub agents for each harness, and fails if a worker starts in its log folder, a trust prompt gets an answer, or a trust record changes. Both run in the pre-commit hooks.
