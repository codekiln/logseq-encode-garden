logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- A manager can replace an agent harness in the same tmux worker pane. The successor reads a short, private Markdown handoff with the work file, pending decisions, and the native transcript locator. It retrieves prior turns as needed.
- ## Why
	- On [[2026-12-18 Fri]], codekiln asked for a new agentic harness that “has a reference to the transcript from the previous agentic harness so that it can kind of continue.” The original Neovim stays open.
- ## Where it lives
	- [dotfiles#635 Document tmux worker handoffs between harnesses](https://github.com/codekiln/dotfiles/pull/635) adds the workflow to the shared tmux skill deployed by RuleSync.
- ## How it is checked
	- The live Claude Code to Codex swap kept the old Neovim pane on the work file, verified Sidekick’s new attachment, and confirmed the successor read the handoff. There is no added user action after naming the worker and successor. Other harness pairings were not tested.
