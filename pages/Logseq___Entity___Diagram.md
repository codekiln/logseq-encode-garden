logseq-entity:: [[Logseq/Entity/Definition]]
see-also:: [[Knowledge/Garden/Idea/Path-Hierarchy-of-Addressable-Objects]], [[Diagram/Mermaid]], [[C4/Diagram]]

- # Diagram
	- In this garden, **Diagram** pages model one diagram that has its own path in the garden: its source text, which the garden can diff, and the picture the published site draws from it.
	- ## What counts as an instance
		- A diagram that pages refer to on its own, such as a system map, a flow or an entity relationship diagram, written in a diagram language such as [[Diagram/Mermaid]], [[D2]] or [[Graphviz]].
		- A diagram drawn for one page and used nowhere else stays inside that page as a code fence. A diagram asked for on its own gets its own page.
		- Not an instance: a page about a diagram language or notation, such as [[Diagram/Mermaid]] or [[C4/Diagram]]; an image file with no source text → [[Logseq/Entity/Asset]]; a diagram a person can change by clicking → [[Logseq/Entity/Web-App]].
	- ## Naming and placement
		- The page sits beneath its subject, at `<Subject>/Diagram/<Name>`, where `<Name>` says what the diagram shows, such as `Request-Flow`. The path stands even when no page has been written for `<Subject>` yet: in Logseq a linked page exists without a file.
		- A diagram with no one subject sits at `Diagram/<Name>`.
	- ## Finding and deduplicating
		- Check `<Subject>/Diagram/`, `Diagram/`, and code fences in the subject's pages that hold the same diagram.
		- `Diagram/` also holds pages about diagram languages, such as [[Diagram/Mermaid]], which are not instances.
	- ## Frontmatter
		- Set `logseq-entity:: [[Logseq/Entity/Diagram]]` to mark an instance.
		- Shared frontmatter conventions live on [[Logseq/Frontmatter]].
	- ## Page shape
		- **H1** — what the diagram shows.
		- **Source** — the diagram's source in a fenced code bullet named for its language. A rendered image, when one is stored, is an [[Logseq/Entity/Asset]] of the page, at `<Subject>/Diagram/<Name>/Asset/Render/<format>`.
		- Comments on a part of the diagram are [[Logseq/Entity/Annotation]]s that name the node or edge.
