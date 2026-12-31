logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- My gardens hold entity definitions that describe what their instances represent, how to name pages, and what information belongs on them.
- ## Complication
	- I want the visual language of a garden to improve over time as its entities and their descriptions improve. An agent that starts from an empty prompt for each illustration can create a different style for each page.
- ## Question
	- How can a garden reuse a visual style and its assets without requiring every agent to generate images?
- ## Answer
	- An entity definition can describe an optional visual role and link to the garden's style guide, approved source and size variants. Each file keeps its provenance and belongs to the existing Asset naming convention. Text or a familiar icon remains available when there is no image.
	- Agents use these descriptions when asked to make an image or when a garden opts in to that task. Ordinary tending does not require an image model. New style work is reviewed for consistency, accessibility and legibility before it replaces accepted work.
- ## Where it lives
	- [Encode Garden PR #1124: Web app design patterns and optional visual assets for entities](https://github.com/codekiln/logseq-encode-garden/pull/1124) adds [[Logseq/Entity/Definition/Visual-Assets]] and a link from [[Logseq/Entity/Definition]].
	- [[UX/Pattern/Small-Web-Apps]] records reusable interface patterns, with related typography and common design failures.
- ## How it is checked
	- An independent reader checks the convention against the missing-image, shared-icon and new-illustration examples. An automated check for visual consistency does not exist yet.
