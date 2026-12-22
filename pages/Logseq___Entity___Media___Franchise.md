logseq-entity:: [[Logseq/Entity/Definition]]
see-also:: [[Logseq/Entity/Media/Discussion]]

- # Media Franchise
	- In this garden, **Media Franchise** pages model a body of works made from one original work and sharing its name, world and rights: novels, films, TV shows, games and whatever else carries the name.
	- ## What counts as a Media Franchise
		- A set of works that spans more than one form or more than one series. Blade Runner began as a novel and now holds films, short films, an animated series and a live-action series. Star Wars holds a main series of films, films outside that series, and TV shows.
		- One ordered run of works of a single kind, such as a trilogy of novels, is a [[Logseq/Entity/Series]] hub. It becomes a franchise page when the garden starts tracking works of another kind under the same name.
		- A business franchise, in which a company licenses its brand and methods to independent operators, as McDonald's does with its restaurants, is part of that company's [[Logseq/Entity/Company]] page.
	- ## Naming
		- The franchise's name as a short top-level page, with hyphens in place of spaces, per [[My/Principle/Referential-Transparency]]: [[Blade-Runner]]. The word `Franchise` stays out of the page name; the frontmatter says what the page is.
		- Things that exist inside the franchise's world nest under the franchise page in one of two namespaces. A character is `<Franchise>/Character/<Name>`, per [[Logseq/Entity/Person/Character]]. Everything else, such as a technology, a place, a group or an invented term, is `<Franchise>/Concept/<Name>`, per [[Logseq/Entity/Fiction/Concept]]: [[Blade-Runner/Concept/Voight-Kampff-Test]].
	- ## Works belong through `part-of::`
		- Each work keeps the name its own entity gives it, such as `Movie/<YY>/<Title>` or `TV/Show/<YY>/<Title>`, and links the franchise with `part-of::`. A work's page name stays the same when the garden starts or stops tracking its franchise.
		- A series inside a franchise is a [[Logseq/Entity/Series]] hub that links the franchise with `part-of::`.
	- ## Frontmatter
		- Mark each instance with `logseq-entity:: [[Logseq/Entity/Media/Franchise]]`.
		- `date-created::` is the year the original work was published, following [[Logseq/Date]].
		- `based-on::` links the original work when it has a page.
		- Shared frontmatter conventions live on [[Logseq/Frontmatter]].
	- ## Page shape
		- An H1 linking the franchise's name to its official site or a reference page.
		- `## About`: the original work, who owns the rights, and what the stories have in common.
		- `## Works`: the works in order of release, each a link when the work has a page and plain text otherwise. A work gets a page when there is something to say about it.
		- `## Sources`.
	- ## Finding and deduplicating
		- Search the name with spaces and with hyphens. Older pages may already use the name as a namespace, as `Star Trek/Q/…` does; the franchise page is the root of that namespace.
	- ## Examples
		- [[Blade-Runner]]
