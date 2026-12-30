logseq-entity:: [[Logseq/Entity/Frontmatter/Definition]]

- # `published-in::` — the publications an article appeared in
	- On an [[Logseq/Entity/Article]] or [[Logseq/Entity/Article/Blog]] page, links the [[Logseq/Entity/Publication]] pages the piece was published in.
	- ## Values
		- One or more comma-separated links to publication pages. The publication the page files under comes first.
		- A piece published in one publication and republished in another keeps one page, filed under the publication where it first appeared. `published-in::` lists both, and the other copy's URL goes under the page's **Links**.
		- A piece that appeared in an issue links its publication here, not the issue. The [[Logseq/Entity/Publication/Issue]] page lists the articles it holds.
		- Omit the property when the publication has no page in the garden.
	- ## Example
		- On [[LangChain/Blog/25/04/How to think about agent frameworks]], `published-in:: [[LangChain/Blog]]`.
		- Synthetic: a post first published on its author's blog and later republished in a magazine files at `Person/Ada-Example/Blog/26/02/<slug>`, and its `published-in::` links the `Person/Ada-Example/Blog` page first and the `Example-Quarterly` page second.
