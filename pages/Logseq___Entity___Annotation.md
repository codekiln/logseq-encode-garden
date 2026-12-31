logseq-entity:: [[Logseq/Entity/Definition]]
see-also:: [[W3C/Web-Annotation-Data-Model]], [[Person/codekiln/GitHub/logseq-gardener/Idea/Comment-on-a-Page-in-a-Page-Beside-It]], [[Knowledge/Garden/Idea/Path-Hierarchy-of-Addressable-Objects]]

- # Annotation
	- In this garden, **Annotation** pages model the comments on one object in the garden, a page, [[Logseq/Entity/Web-App]] or [[Logseq/Entity/Diagram]], each comment tied to the revision its writer saw and, when it is about one part, to that part.
	- ## What counts as an instance
		- A page at `<Subject>/Annotation` that holds the comments on `<Subject>`. The subject page changes only to link its Annotation page.
		- Not an instance: the reasoning behind a subject, written to be read as a whole → [[Logseq/Entity/Discussion]]. A thread held on another site → [[Logseq/Entity/Forum/Post]].
	- ## Naming and placement
		- One Annotation page per subject, at `<Subject>/Annotation`. The subject page links it in `see-also::`.
	- ## Each comment
		- Each comment is one top-level bullet, with replies nested under it. The bullet carries these properties, after the target, selector and state of the [[W3C/Web-Annotation-Data-Model]]:
			- The property `annotation-revision::` holds the git commit of the garden the writer read, so the comment is about the subject as it was at that commit. For an object hosted outside the garden, such as a [[Claude/Artifact]], it holds the host's version id, or the date the writer saw it when the host shows none.
			- The property `annotation-quote::` holds the exact text the comment is about, when it is about one passage. A comment without it is about the whole subject.
			- The property `annotation-part::` names the part of a web app or diagram the comment is about, such as a screen, a component state or a node, by the name the subject uses for it.
		- When the part is a bullet with an `id::`, the comment holds a [[Logseq/Block/Reference]] to it as well as the quote, so a reader can follow the reference while the bullet exists and fall back to the quote after it changes.
		- The comment's text follows its properties. A comment from codekiln starts with [[My Note]]; a comment from an AI agent starts with [[AI/Response]].
	- ## Frontmatter
		- Set `logseq-entity:: [[Logseq/Entity/Annotation]]` to mark an instance.
		- Shared frontmatter conventions live on [[Logseq/Frontmatter]].
