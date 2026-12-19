logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- An agent asked for a week review writes it at `Week/Review/<YY>/<MM>/<DD>-Sun`, named for the Sunday that ends the Monday to Sunday week, in the shape [[Logseq/Entity/Week/Review]] defines. My own writing comes first on the page, and the agent's review sits under one `[[AI/Response]]` block. My private work garden has its own definition and its own review each week; a public review names nothing from work and never links there.
- ## Why
	- On [[2026-12-19 Sat]] at 07:13 I asked: "can you make a dedicated fable agent manage subagents to research write a week review of my work [...], public technical life (encode garden, dotfiles) in a standard spot for week review in both that we can follow going forwards? i have some precedent here." My earlier reviews, such as [[Week/Review/26/11/29-Sun]], gave the name; nothing told an agent where a review goes or what it holds.
- ## Where it lives
	- [[Logseq/Entity/Week/Review]], added in [logseq-encode-garden#837 docs(week): add the Week Review entity and the review of 2026-W51](https://github.com/codekiln/logseq-encode-garden/pull/837), defines the page's name, properties, sections and sources, and the rule that keeps work out.
	- [[Week/Review/26/12/20-Sun]], from the same pull request, is the first review written to it.
	- The same pull request adds a line to `.rulesync/rules/overview.md`, the garden's rules for agents, that sends an agent writing a week review to the entity page.
- ## How it is checked
	- There is no mechanical check yet. The garden's `logseq-page-names` hook checks the page name on every commit, and its `identity-guard` hook scans each staged page; nothing checks a review's sections or that it leaves work out.
