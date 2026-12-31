logseq-entity:: [[Logseq/Entity/Definition]]
see-also:: [[Knowledge Garden]], [[Logseq/Entity/Repo]], [[Logseq/Entity/Person/Knowledge Gardener]]

- # Garden
	- In this garden, **Garden** pages model one [[Knowledge Garden]]: a body of linked notes kept and grown over time, such as a Logseq graph, a public wiki or a second brain, treated as a place to read rather than as the code that stores it.
	- ## What counts as a Garden
		- A named collection of notes with its own home, usually a published site, that someone tends over time. One of codekiln's own gardens, or another person's public garden.
		- Not this entity: the repository that stores a garden's files → [[Logseq/Entity/Repo]]. The person who keeps it → [[Logseq/Entity/Person/Knowledge Gardener]]. A single essay or note from it → [[Logseq/Entity/Article]]. A site cited for its design rather than its notes → [[Logseq/Entity/Website]]. The idea of knowledge gardens in general → [[Knowledge Garden]].
	- ## Garden and Repo
		- A garden kept in git has two pages: the Garden page for the garden as a place to read, and the [[Logseq/Entity/Repo]] page for its repository. Each links to the other near the top, so a reader on either page finds both.
		- Keep the two apart rather than listing both entities on one page. The Repo page carries the repository's details; the Garden page carries what the garden is for and how to enter it.
	- ## How to name instance pages
		- codekiln's own gardens: `My/Knowledge/Garden/<garden-name>`, using the repository's name when the garden lives in one, for example [[My/Knowledge/Garden/logseq-encode-garden]].
		- Another person's garden: `Person/<Full Name>/Garden`, a child of that person's hub, as [[Logseq/Entity/Person/Knowledge Gardener]] describes, for example [[Person/Maggie Appleton/Garden]].
	- ## Finding and deduplicating
		- Check `My/Knowledge/Garden/`, the owner's `Person/<Name>/Garden`, pages tagged [[Knowledge Garden]], and body mentions of the garden's URL before filing a new page.
	- ## Frontmatter
		- Set `logseq-entity:: [[Logseq/Entity/Garden]]`.
		- Shared frontmatter conventions live on [[Logseq/Frontmatter]].
	- ## Page shape
		- H1: the garden's name, linked to its published site when it has one.
		- Near the top: where to read it (the published site) and, for a garden kept in git, a link to its Repo page.
		- Lean bullets after that: what the garden covers and who tends it.
	- ## Examples in this garden
		- [[My/Knowledge/Garden/logseq-encode-garden]], whose repository is [[Person/codekiln/GitHub/logseq-encode-garden]].
