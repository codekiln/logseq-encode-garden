logseq-entity:: [[Logseq/Entity/Frontmatter/Definition]]

- # `publication-platform::` — the service that hosts a publication
	- On a [[Logseq/Entity/Publication]] page, links the platform that hosts the title and sends it to readers, such as [[Substack]] or [[beehiv]].
	- ## Values
		- One link to the platform's page. The platform page keeps whatever entity it already is, such as a [[Logseq/Entity/Company]] or a [[Logseq/Entity/Software/Project]].
		- Omit the property for a self-hosted site or when the platform is unknown.
		- When the title switches to another platform, the value changes to the new one, and the page's **Notes** record the move with its date. The publication page keeps its name and path.
		- The platform is not the publisher. The publisher goes in `created-by::`.
	- ## Example
		- *One Useful Thing*, a newsletter hosted on Substack, takes `publication-platform:: [[Substack]]`.
		- [[LangChain/Blog]] omits the property: its posts are served from LangChain's own site.
