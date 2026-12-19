logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- Agents avoid any step that reads another app's private data on my Mac, or warn me first on a Decision page. In Claude Code and Codex a hook blocks such a step, names it and says why: a path into another app's container, a search of my whole home folder, or a run of the 1Password CLI `op`. My shell no longer runs `op` while it starts; `op`'s Tab completion loads the first time I press Tab after `op`.
- ## Why
	- On [[2026-12-18 Fri]] at 15:33, macOS asked whether "claude" may access data from other apps, with no warning. I said: "Whoops, somebody didn't tell me about this."
	- The [[MacOS/TCC]] log showed `op`, run by my zsh startup in an agent's first shell, reading 1Password's group container. No agent's own step caused it.
- ## Where it lives
	- [[My/AI/Rule/Warn-Me-Before-Reaching-Another-Apps-Data]] and [[MacOS/TCC/Decision/Let-Claude-Code-Reach-Other-Apps-Data]], added in [logseq-encode-garden#834 docs(macos): ask whether Claude Code keeps Don't Allow for other apps' data](https://github.com/codekiln/logseq-encode-garden/pull/834), state the rule and bring me the Don't Allow decision.
	- [dotfiles#783 feat(agents): block steps that reach another app's data, and run no op while zsh starts](https://github.com/codekiln/dotfiles/pull/783) adds the `check-other-app-data` hook, the global rules section quoting the rule page and the zsh change, for [dotfiles#778 Agents raise macOS's "access data from other apps" prompt with no warning](https://github.com/codekiln/dotfiles/issues/778).
	- [dotfiles#787 fix(hooks): keep both preToolUse checks under one key](https://github.com/codekiln/dotfiles/pull/787) keeps the install guard from [[My/AI/Improvement/26/12/19-Ask-Before-a-Machine-Wide-Install]] beside this one, after the two pull requests each added a `preToolUse` key.
	- [dotfiles#786 docs: sync and archive the guard-other-app-data change](https://github.com/codekiln/dotfiles/pull/786) adds the `other-app-data-guard` spec.
- ## How it is checked
	- `test/check-other-app-data.sh` in the dotfiles, run by the pre-commit hook, feeds the hook blocked and allowed steps as Claude Code and Codex payloads and checks that its message names the step, the reason and the rule. It runs the zsh `op` block with a stand-in `op` to show no shell start runs it, and fails on a second `preToolUse` key.
