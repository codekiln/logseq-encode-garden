logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-26 Sat]]
week:: 2026-W52

- ## Situation
	- A managing agent starts each worker with `tmux:ai-lazyvim`, in its own [[tmux]] window, in a clone or linked worktree under the [[ghq]] root. The worker can be [[Claude Code]] or [[Codex]], OpenAI's coding agent.
	- Both harnesses ask *Trust this folder?* the first time they start in a repository. For Claude Code, `claude-code:trust-ghq` already marks each git root under the ghq root trusted before it starts.
- ## Complication
	- Codex had no such step, so a Codex worker in a fresh clone or worktree sat at its folder-trust prompt until someone answered it. codekiln asked on 2026-12-26 for Codex workers to trust ghq repository roots the way Claude workers do, without global trust or auto-accepting prompts.
- ## Question
	- How does a Codex worker start in a ghq repository or worktree without stopping at the trust prompt, while trusting nothing else?
- ## Answer
	- Before the launcher opens a Codex window, `codex:ready` writes `projects."<repository root>".trust_level = "trusted"` to Codex's `config.toml` through Codex's own app server, the same entry Codex's prompt writes. For a linked worktree it writes the main repository's root, the key Codex 0.180.0 looks a worktree up under.
	- It refuses a folder outside the ghq root, a symlink that resolves outside it, a folder in no repository and a submodule, and it leaves any existing entry that isn't `trusted` as it is. A rerun writes nothing.
	- The class: a harness with a first-run prompt that the launcher handles for one harness and not another, so workers of the other harness stall unattended.
- ## Where it lives
	- [dotfiles#1102 codex:ready trusts a ghq repository's root for Codex workers](https://github.com/codekiln/dotfiles/pull/1102), for [dotfiles#1101 Codex workers trust ghq repository roots the way Claude workers do](https://github.com/codekiln/dotfiles/issues/1101): the `codex:ready` step, its OpenSpec change and its test.
- ## How it is checked
	- `test/codex-ready-trust-ghq.sh`, run by Lefthook, drives `codex:ready` against the real Codex app server in a throwaway `CODEX_HOME`: a fresh clone, a linked worktree, a symlink escape, outside and non-repository folders, explicit untrusted entries and a second run. It then starts the real Codex TUI in the worktree and fails if Codex asks to trust it, so a Codex release that keys trust differently fails the test.
