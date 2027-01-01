logseq-entity:: [[Logseq/Entity/Definition]]
see-also:: [[Knowledge Garden]], [[Logseq/Entity/Repo]], [[Logseq/Entity/Person/Knowledge Gardener]]

- # Garden
	- In this garden, **Garden** pages model one [[Knowledge Garden]]: a body of linked notes kept and grown over time, such as a Logseq graph, a public wiki or a second brain, treated as a place to read rather than as the code that stores it.
	- ## What counts as a Garden
		- A named collection of notes with its own home, usually a published site, that someone tends over time. One of codekiln's own gardens, or another person's public garden.
		- Not this entity: the repository that stores a garden's files → [[Logseq/Entity/Repo]]. The person who keeps it → [[Logseq/Entity/Person/Knowledge Gardener]]. A single essay or note from it → [[Logseq/Entity/Article]]. A site cited for its design rather than its notes → [[Logseq/Entity/Website]]. The idea of knowledge gardens in general → [[Knowledge Garden]].
	- ## Garden and Repo
		- A garden that lives in one repository has one standard page, the repository's page in its creator's namespace, and that page carries both types: `logseq-entity:: [[Logseq/Entity/Garden]], [[Logseq/Entity/Repo]]`. The garden and its repository are one thing seen two ways, so a second page would only repeat the first.
		- The standard page names its creator in `created-by::`, linked to a [[Logseq/Entity/Person]] page or an organization page, and links both the published site and the source.
		- Keep separate pages only for things that are truly distinct, such as a garden spread across several repositories, or a repository that holds more than one garden.
		- An address that an older page used keeps working. Logseq's `alias::` reaches the standard page inside the graph and through the published site's `#/page/` address, but the published site serves no page at an alias's own path, so a page that was already published stays as a short pointer to the standard page instead of becoming an alias.
	- ## How to name instance pages
		- A garden that lives in one repository: the repository's page in its creator's namespace, `Person/<Full Name>/GitHub/<repo-name>` or the organization's equivalent, as [[Logseq/Entity/Repo]] names it. For example [[Person/codekiln/GitHub/logseq-encode-garden]].
		- A garden with no repository: a page under its owner's person or organization namespace, such as `Person/<Full Name>/Garden`, a child of that person's hub, as [[Logseq/Entity/Person/Knowledge Gardener]] describes. For example [[Person/Maggie Appleton/Garden]].
	- ## Finding and deduplicating
		- Check the creator's repository pages, `My/Knowledge/Garden/`, the owner's `Person/<Name>/Garden`, pages tagged [[Knowledge Garden]], and body mentions of the garden's URL before filing a new page.
	- ## Frontmatter
		- Set `logseq-entity:: [[Logseq/Entity/Garden]]`, with `[[Logseq/Entity/Repo]]` beside it when the garden lives in one repository.
		- `created-by::` — the person or organization that keeps the garden.
		- Shared frontmatter conventions live on [[Logseq/Frontmatter]].
	- ## Page shape
		- H1: the garden's name, linked to its published site when it has one.
		- On a standard page that carries both types, the H1 follows [[Logseq/Entity/Repo]] and links the repository, and the published site is the first link under it.
		- Near the top: where to read it (the published site) and, for a garden kept in git, where its source is.
		- Lean bullets after that: what the garden covers and who tends it.
	- ## Examples in this garden
		- [[Person/codekiln/GitHub/logseq-encode-garden]], the standard page for this garden and its repository. [[My/Knowledge/Garden/logseq-encode-garden]] is its older address and points there.
