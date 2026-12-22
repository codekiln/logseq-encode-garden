logseq-entity:: [[Logseq/Entity/Definition]]
see-also:: [[Logseq/Entity/Media/Discussion]]

- # Streaming Service
	- In this garden, **Streaming Service** pages model a service that streams films, shows or music to its subscribers or viewers under one name.
	- ## What counts as a Streaming Service
		- The service a person opens to watch or listen: Prime Video, Netflix, Spotify. It is the thing a show is released on.
		- The company that owns the service is a [[Logseq/Entity/Company]]. Amazon is the company and Prime Video is its service, so they are separate pages. When the company and the service share one name, as Netflix does, one page carries both: `logseq-entity:: [[Logseq/Entity/Company]], [[Logseq/Entity/Media/Streaming-Service]]`.
		- The studio that makes a show and the label that releases a recording are different things from the service that streams them. A label is a [[Logseq/Entity/Music/Label]].
	- ## Naming
		- The service's current name as a short top-level page, with hyphens in place of spaces: [[Prime-Video]]. A service that changes its name keeps one page under the current name, and the body lists the former names.
	- ## Frontmatter
		- Mark each instance with `logseq-entity:: [[Logseq/Entity/Media/Streaming-Service]]`.
		- `date-created::` is the date the service launched, following [[Logseq/Date]].
		- `created-by::` links the owning company when that company has a page.
		- Shared frontmatter conventions live on [[Logseq/Frontmatter]].
	- ## Page shape
		- An H1 linking the service's name to its site, then what it streams, who owns it, and when it launched.
		- A show or film page links the service from its `## Release` section. Those backlinks are the service's list of works, so the service page lists works only to add notes about them.
	- ## Finding and deduplicating
		- Search the current name, former names and the service's domain.
	- ## Examples
		- [[Prime-Video]]
