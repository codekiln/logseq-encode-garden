logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- An agent asks me on a Decision page before a command that changes every installed tool on my machine, such as `mise install --force`, `mise upgrade`, `brew cleanup` or `uv tool upgrade --all`. In Claude Code and Codex a hook refuses such a command run directly and links the rule. Installing one named tool, and `mise run update`, still run.
- ## Why
	- On [[2026-12-18 Fri]] at about 15:40, a worker ran `mise install --force` in a scratch project to re-check one tool. It reinstalled every global tool, left eza and yazi missing, and deadlocked every commit hook on the machine. I said: "it weirds me out a little bit that agents are running mise install --force without checking with me."
- ## Where it lives
	- [[My/AI/Rule/Ask-Before-a-Machine-Wide-Install]], added in [logseq-encode-garden#833 docs(rule): ask codekiln before a machine-wide install](https://github.com/codekiln/logseq-encode-garden/pull/833), states the rule.
	- [dotfiles#779 feat(hooks): refuse machine-wide installs without codekiln's go](https://github.com/codekiln/dotfiles/pull/779) adds the `check-fleet-wide-install` hook and a section in the global rules quoting the rule page, for [dotfiles#774 Agents run machine-wide installs without codekiln's go](https://github.com/codekiln/dotfiles/issues/774). Its `design.md` says why a hook beat a permission deny rule.
	- [dotfiles#780 docs: sync and archive the fleet-wide-install-guard change](https://github.com/codekiln/dotfiles/pull/780) adds the `fleet-wide-install-guard` spec.
- ## How it is checked
	- `test/check-fleet-wide-install.sh` in the dotfiles feeds the hook the refused commands and the passing ones, including `mise run update`, without running an install, and checks the generated Claude Code and Codex hook files.
