logseq-entity:: [[Logseq/Entity/Definition]]
logseq-entity-hierarchy-type:: [[Logseq/Entity/Hierarchy/Frontmatter/Type/extends]]
see-also:: [[My/Tactic/Design/Make Prototypes]], [[Knowledge/Garden/Idea/Path-Hierarchy-of-Addressable-Objects]]

- # Prototype
	- In this garden, **Prototype** pages model a clickable prototype: a [[Logseq/Entity/Web-App]] made to answer a design question, kept with the design it serves.
	- ## What counts as an instance
		- A set of screens a person can click through, built to try one way of solving a design problem before the real thing is built.
		- Several prototypes of one design, each trying a different answer, are separate instances, per [[My/Tactic/Design/Make Prototypes]].
		- Not an instance: an app meant for lasting use → [[Logseq/Entity/Web-App]]; a picture of a screen with nothing to click → [[Logseq/Entity/Asset]].
	- ## Naming and placement
		- The page sits beneath the design it serves, at `<Design>/Prototype/<Name>`, where `<Name>` names the answer the prototype tries, such as `One-Long-Scroll`.
		- `<Design>` is the path of the design or the screen it serves, such as `Recipe-Site/Home-Page`. The path stands even when no page has been written for the design yet: in Logseq a linked page exists without a file.
		- A prototype that serves no one design sits at `Prototype/<Name>`.
	- ## Finding and deduplicating
		- Check `<Design>/Prototype/`, `Prototype/`, and page bodies that mention the prototype's URL.
	- ## Frontmatter
		- Set `logseq-entity:: [[Logseq/Entity/Web-App/Prototype]]` to mark an instance. Everything else follows [[Logseq/Entity/Web-App]].
	- ## Page shape
		- **First line** — the design question the prototype answers.
		- **Result** — once people have tried it, a `## Result` section says what they did with it and what the design keeps or drops.
