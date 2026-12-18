logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- When [[mise]] rewrites a tracked `mise.lock` while it installs tools or runs a task, and nobody changed `mise.toml`, an agent commits the file by itself in its own pull request. The agent doesn't discard the change, and doesn't fold it into unrelated work.
	- When a tool's version changed, the agent first finds what changed it, and names the old and new versions in the pull request. A lockfile format upgrade is a separate change.
- ## Why
	- [[Person/codekiln]] on 2026-12-18, about a stray `mise.lock` diff in the [[Person/codekiln/GitHub/logseq-gardener]] main checkout: "have a subagent here either discard or commit and push the mise lock file. I'm not sure which one. It should be based on a principle that's recorded to the repos so that this one-off problem doesn't happen again."
	- mise 2026.12.7 adds `unsupported_platforms` entries each time it installs tools, so a discarded change came back on the next run in every worktree. Committing the file stops the rewrites.
- ## Where it lives
	- [dotfiles#589 Agents commit what mise writes to a project's mise.lock instead of leaving it uncommitted](https://github.com/codekiln/dotfiles/issues/589) is the issue.
	- [dotfiles#590 feat(ai): commit what mise writes to a project's mise.lock (#589)](https://github.com/codekiln/dotfiles/pull/590) adds the section "Commit what mise writes to a project's `mise.lock`" to `chezmoi/dot_aiglobal/dot_rulesync/rules/overview.md`, which reaches the [[Claude Code]], [[Codex/CLI]] and [[GitHub/CoPilot/CLI]] rule files.
	- [dotfiles#591 docs: sync and archive the commit-mise-lock-rewrites change](https://github.com/codekiln/dotfiles/pull/591) syncs and archives the OpenSpec change, and adds the spec `openspec/specs/mise-lock-rewrites/spec.md`.
	- [logseq-gardener#1169 build(mise): record that mr-boxington and release-plz have no macOS Intel build](https://github.com/codekiln/logseq-gardener/pull/1169) commits the rewritten `mise.lock` that prompted the rule.
- ## How it is checked
	- There is no mechanical check yet. A CI check that fails when `mise install` leaves `mise.lock` modified was left out, because CI can run a different mise version than the one on my machine.
