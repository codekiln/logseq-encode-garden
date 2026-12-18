logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- When I ask an agent to improve how my agents work, it adds a page for the change to [[My/AI/Improvement]] once the change merges, or to my private work garden when the change affects only my work. The week's pages are listed under their week on [[My/AI/Improvement]] for review.
- ## Why
	- [[Person/codekiln]] at 09:00 ET: "I'd kind of like to keep track of process improvements that I'm making to my agents over time. [...] anytime I ask AI to improve something about my setup with AI, over time, it should add a new page in here for each thing. It's like a changelog in a way. I want to look back at the things that have improved over the week and kind of review them."
- ## Where it lives
	- [dotfiles#608 log each improvement to codekiln's agents](https://github.com/codekiln/dotfiles/pull/608) adds the section "Log each improvement to how codekiln's agents work" to the global rule and the global skill `log-agent-improvement`, which holds the steps and the weekly check. [[Claude Code]], [[Codex/CLI]] and [[GitHub/CoPilot/CLI]] read the rule on every computer. [[CursorAI/CLI]] loads no global rules but lists the global skills, so the skill's description is what reaches it outside a repository.
	- [[Logseq/Entity/AI/Improvement]] defines the pages in this garden.
- ## How it is checked
	- The skill's `find-unlogged.sh` lists the past week's merged pull requests that changed agent configuration in my dotfiles and gardens and that no log page links. It runs at the weekly review; whatever it lists is a miss.
	- `test/log-agent-improvement.sh` in my dotfiles checks that the rule and skill reach every harness the global config targets, and that the check finds exactly the unlogged pull requests in a fixture.
