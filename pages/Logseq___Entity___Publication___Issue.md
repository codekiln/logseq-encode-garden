logseq-entity:: [[Logseq/Entity/Definition]]
logseq-entity-hierarchy-type:: [[Logseq/Entity/Hierarchy/Frontmatter/Type/part-of]]

- # Publication Issue
	- In this garden, **Publication Issue** pages model one dated or numbered issue of a [[Logseq/Entity/Publication]] that gathers several articles, such as an issue of a magazine or a scholarly journal.
	- ## What counts as a Publication Issue
		- An issue noted as a whole: its theme, its table of contents, or two or more of its articles the garden holds.
		- Not a Publication Issue: a newsletter installment that is a single post, which is an [[Logseq/Entity/Article]] or an [[Logseq/Entity/Article/Blog]] even when the newsletter numbers it as an issue; the publication itself; one article from an issue.
		- An issue page is created only when the garden notes the issue as a whole. An article from an issue needs no issue page.
	- ## Naming and placement
		- An issue files beneath its publication's page: `<Publication>/Issue/<YY>/<MM>`, adding `/<DD>` for a title that publishes more often than monthly.
		- A title that prints an issue number or a volume and number keeps the date path and puts the number in the H1: `- # [Volume 12, Issue 3](https://example.com/issues/12-3)`.
		- An issue covering two months uses the first of them.
		- Articles from the issue file beneath the publication, as `<Publication>/Article/<YY>/<MM>/<Title>`, not beneath the issue.
	- ## Finding and deduplicating
		- Search in order: the issue URL; the publication's `Issue/<YY>/<MM>` path; the printed volume and number. One page per issue.
	- ## Frontmatter
		- Mark instances with **`logseq-entity:: [[Logseq/Entity/Publication/Issue]]`**.
		- **`part-of::`** — required; the publication page.
		- **`date-created::`** — the cover date of the issue, per [[Logseq/Date]].
		- Shared frontmatter conventions live on [[Logseq/Frontmatter]].
	- ## Page shape
		- The first body block is an H1 linking the issue's page, with the issue's printed date or number: `- # [March 2026](https://example.com/issues/2026-03)`.
		- One sentence under the H1 names the issue's theme when it has one.
		- A **Contents** section lists the articles in printed order as bullets, linking each article page the garden holds and naming the rest in plain text, as an album page lists its tracks.
	- ## Example
		- Synthetic: `Example-Quarterly/Issue/26/03`, with `part-of::` linking the `Example-Quarterly` page, and a Contents list linking `Example-Quarterly/Article/26/03/<Title>`.
