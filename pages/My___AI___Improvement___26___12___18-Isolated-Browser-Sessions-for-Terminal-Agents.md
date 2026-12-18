logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- A terminal agent can use Playwright CLI for a website task in a separate headless Chrome session. It checks the result and closes the session it created.
- ## Why
	- On [[2026-12-18 Fri]], codekiln described a workflow where “I defer some activity to my AI agents and they go and click through a website and take care of it.” Each agent needs to do its own browser work without taking the user's keyboard focus.
- ## Where it lives
	- [dotfiles#638 Teach isolated terminal browser sessions](https://github.com/codekiln/dotfiles/pull/638) installs the `terminal-browser` skill through the shared RuleSync configuration.
- ## How it is checked
	- A fresh tmux Codex worker opened Example Domain in headless Chrome, clicked through to IANA, verified the destination and closed its session. RuleSync generation was checked for Claude Code, Codex CLI and Copilot CLI. The skill takes effect with normal dotfiles convergence. The browser may need the usual approval for first use or a separate sign-in for an authenticated site.
