logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- The `terminal-browser` skill says how each harness reaches a signed-in site: Claude Code through Claude in Chrome, Codex by its Chrome route tried once, and other harnesses by handing the step to a Claude session. It checks the page is signed in before reporting and never types credentials. The class: a browser route that works only for public pages and reports a sign-in page as the result.
- ## Why
	- On 2026-12-18 at about 13:45 ET, relayed by a managing agent: Playwright doesn't work with 1Password, which makes signing in hard.
- ## Where it lives
	- [dotfiles#648 name the signed-in browser route for each harness](https://github.com/codekiln/dotfiles/pull/648), for [dotfiles#640](https://github.com/codekiln/dotfiles/issues/640). It follows [[My/AI/Improvement/26/12/18-Isolated-Browser-Sessions-for-Terminal-Agents]].
- ## How it is checked
	- No mechanical check; it was tried with a real Codex worker and a Claude in Chrome session.
