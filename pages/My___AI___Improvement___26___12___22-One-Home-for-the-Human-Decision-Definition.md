logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- [[Logseq/Entity/Decision/Human]] is now the one home of the Human Decision definition. The work garden's `Meta/Entities/Decision/Human` translates it into Obsidian, links back with `proxy-for:` and the upstream commit it matches, and keeps only its format and work-only additions. An agent improves the definition here first and carries the change to the translation.
	- [[Logseq/Entity/Decision/Human/Discussion]] explains what the entity is for and why it is shaped the way it is.
- ## Why
	- On 2026-12-22: "the principle I try to keep is that workflow-centric Knowledge Garden entity definitions that are not specific to work should have their proper home in my encode garden, and be proxied or translated to obsidian in [my work garden]. ... I want my agents to be using a sort of central decision record and improving it over time and then propagating those improvements out to the gardens that use it."
	- The two definitions had been written separately and drifted: the work garden lacked `## Why it's mine` and `## Evidence`, and this garden lacked `decided::` and the draft-page relationship.
- ## Where it lives
	- This page's pull request in logseq-encode-garden merges the general parts into [[Logseq/Entity/Decision/Human]] and adds its Discussion page.
	- A pull request in the work garden on the same day turns `Meta/Entities/Decision/Human` and `Meta/Entities/Decision` into translations of this garden's pages.
- ## How it is checked
	- No mechanical check yet. The proxy fields record the upstream commit each translation matches, so a periodic tend can list a translation that has fallen behind.
