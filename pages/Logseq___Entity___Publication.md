logseq-entity:: [[Logseq/Entity/Definition]]
see-also:: [[Logseq/Entity/Publication/Discussion]]

- # Publication
	- In this garden, **Publication** pages model a blog, newsletter, magazine or scholarly journal that keeps publishing installments under one name. Its installments and its publisher have pages of their own, and its platform is a property.
	- ## What counts as a Publication
		- A title that readers follow or subscribe to and that releases posts, articles or issues under one name: a person's blog, a company blog, a newsletter, a magazine, a newspaper, a scholarly journal.
		- One title is one Publication, whatever forms it takes. A newsletter whose every post also has a page on the web is one Publication page whose `publication-form::` lists [[Blog]] and [[Newsletter]].
		- Not a Publication:
			- One post, article or essay. That is a [[Logseq/Entity/Article]], or a [[Logseq/Entity/Article/Blog]] for a post on a person's blog.
			- One issue that gathers several articles. That is a [[Logseq/Entity/Publication/Issue]].
			- A show that publishes only audio or video episodes. That is a [[Logseq/Entity/Podcast]], which needs no Publication page. A Publication page is added above a show only when the same title also publishes in another form.
			- The person, company or organization that publishes the title, which keeps its own [[Logseq/Entity/Person]], [[Logseq/Entity/Company]] or [[Logseq/Entity/Organization]] page.
			- The platform that hosts it, such as [[Substack]] or [[beehiv]]. A platform page keeps whatever entity it already is.
			- A site notable as a site rather than for what it publishes. That is a [[Logseq/Entity/Website]].
			- A named, ordered run of installments inside a publication. That is a [[Logseq/Entity/Series]] combined with the installments' own entity.
	- ## Roles around a Publication
		- **Publisher** — the person, company or organization responsible for the title, linked with `created-by::`. For a one-person blog that is the author; for a company blog, the company; for a magazine, the organization that publishes it.
		- **Authors and editors** — an article's `created-by::` names its byline. Editors and regular contributors are named in the publication's body, since they change over time.
		- **Platform** — [[Logseq/Entity/Publication/Frontmatter/publication-platform]] names the service that hosts the title. A title that changes platforms stays the same Publication; only this property changes.
		- **Form** — [[Logseq/Entity/Publication/Frontmatter/publication-form]] lists the forms the title publishes in.
		- **Installments** — each article or post links its publication with [[Logseq/Entity/Article/Frontmatter/published-in]]. A podcast show that is one form of the title links it with `part-of::`.
	- ## Naming and placement
		- The publication page is the namespace its installments file under, as a show's `Pod` page is for its episodes:
			- `Person/<Name>/Blog` for the one publication a person writes, whether it is called a blog or a newsletter, as `Person/Ethan Mollick/Blog` is for *One Useful Thing*. Posts file beneath it as `Person/<Name>/Blog/<YY>/<MM>/<slug>`, per [[Logseq/Entity/Article/Blog]].
				- A new page's name has no spaces, per [[My/Principle/Referential-Transparency]], so when the person's namespace has one, as `Person/Ethan Mollick` does, the publication page is created only after that namespace is renamed with hyphens. Until then its posts stay filed without `published-in::`. A `Person/<Name>/Blog` page that already has a file, such as [[Person/Przemysław Szypowicz/Blog]], is used as it is.
			- `<Company>/Blog` for a company's or organization's blog, as with [[LangChain/Blog]]. Posts file beneath it as `<Company>/Blog/<YY>/<MM>/<Title>`.
			- `<Publication>` as a short top-level name for a title known by its own name, with several authors, or with several forms, such as a magazine or a newsletter that also runs a podcast. Articles file beneath it as `<Publication>/Article/<YY>/<MM>/<Title>`, a podcast as `<Publication>/Pod`, and issues as `<Publication>/Issue/…`.
		- A person's second publication, or one with its own name and co-authors, takes the `<Publication>` form rather than a second `Person/<Name>/Blog`.
		- A platform name is never a path segment for a new page. A title keeps its path when it changes platforms. Pages filed under a platform segment, such as [[NextKickLabs/Substack]], stay as filed until a migration is asked for.
		- When the top-level name already links to something else in the garden, those links move to a page of their own before the name becomes the publication page, as the machine-learning sense of [[Latent-Space]] moved to [[AI/Concept/Latent-Space]].
		- The H1 uses the title as the publication itself prints it, which may differ from the path.
	- ## Finding and deduplicating
		- Search in order: the home URL and its domain; the feed URL; the published title; the platform address, such as a `<name>.substack.com` address that redirects to a custom domain; for a magazine or journal, its ISSN; then `Person/*/Blog`, `*/Blog`, `*/Substack` and top-level pages with the title. Classify as existing, similar, new, or blocked.
		- Compare URLs after dropping `www.`, a trailing slash, and tracking parameters such as `utm_source`. `https://www.latent.space/p/…` and `https://latent.space/p/…` are the same post.
		- One page per title. A title published in several forms keeps one page; a title that changed its name keeps one page, with the former name in the body.
		- A Publication page is created when the garden holds two or more of its installments, when it is followed with [[Logseq/Entity/Feed/Subscribed]], or when codekiln asks for one.
	- ## Frontmatter
		- **`logseq-entity::`** — required: `[[Logseq/Entity/Publication]]`, followed by [[Logseq/Entity/Feed/Subscribed]] when the feed is followed.
		- **`publication-form::`** — required; see [[Logseq/Entity/Publication/Frontmatter/publication-form]].
		- **`created-by::`** — the publisher, when its page exists.
		- **`publication-platform::`** — optional; see [[Logseq/Entity/Publication/Frontmatter/publication-platform]].
		- **`date-created::`** — optional; the date the title launched, per [[Logseq/Date]].
		- Shared frontmatter conventions live on [[Logseq/Frontmatter]].
		- Every property above holds a page link or a date, so a garden with YAML frontmatter writes the same keys with the links quoted:
			- ~~~yaml
			  logseq-entity: "[[Logseq/Entity/Publication]]"
			  publication-form: ["[[Blog]]", "[[Newsletter]]"]
			  publication-platform: "[[Substack]]"
			  created-by: "[[Person/Ethan Mollick]]"
			  ~~~
	- ## Page shape
		- The first body block is an H1 linking the publication's home page: `- # [One Useful Thing](https://www.oneusefulthing.org/)`.
		- One sentence under the H1 says who publishes it and what it covers.
		- Optional sections, kept only when there is something to put in them: **Notes**, for what is true of the whole title, such as its schedule, editors or a platform move; **Links**, for the feed, an archive or a podcast that lives elsewhere.
		- Installments are not listed by hand. Logseq's namespace listing and the backlinks from `published-in::` show the ones the garden holds.
		- Reasoning about the publication, such as why to follow it, goes on its `<Publication>/Discussion` page, per [[Logseq/Entity/Discussion]].
	- ## Relationship to other entities
		- [[Logseq/Entity/Article]] and [[Logseq/Entity/Article/Blog]] — one installment each, linked with `published-in::`.
		- [[Logseq/Entity/Publication/Issue]] — one issue that gathers several articles, part of its publication.
		- [[Logseq/Entity/Podcast]] — a show; when the show is one form of a broader title, it sits beneath the publication page and carries `part-of::` that page.
		- [[Logseq/Entity/Series]] — an ordered run of installments inside a publication, such as a numbered essay run, named per that page.
		- [[Logseq/Entity/Feed/Subscribed]] — also marks a Publication page whose feed codekiln follows.
	- ## Examples
		- [[LangChain/Blog]] — a company blog whose posts moved between three addresses, all of which name the same posts.
		- [[Latent-Space]] — a newsletter whose posts are web pages and which runs a podcast, [[Latent-Space/Pod]], with `part-of:: [[Latent-Space]]` on the show.
		- [[Person/Fernando Lucktermberg/Blog]] — *Next Kick Labs*, one person's newsletter on [[Substack]] with a custom domain.
		- [[Person/Przemysław Szypowicz/Blog]] — a personal blog whose feed codekiln follows.
		- `Person/Ethan Mollick/Blog` would hold *One Useful Thing*, a newsletter on [[Substack]] whose posts are also web pages, with `publication-form:: [[Blog]], [[Newsletter]]` and `publication-platform:: [[Substack]]`. Its Substack address, `oneusefulthing.substack.com`, redirects to `www.oneusefulthing.org`.
		- Synthetic: a magazine at `Example-Quarterly`, with `publication-form:: [[Magazine]]`, its articles at `Example-Quarterly/Article/26/03/<Title>` and the issue that gathers them at `Example-Quarterly/Issue/26/03`.
		- Synthetic: a newsletter with a podcast at `Example-Signal`, with `publication-form:: [[Newsletter]], [[Podcast]]`, its posts at `Example-Signal/Article/26/05/<Title>` and its show at `Example-Signal/Pod`, whose `part-of::` links the `Example-Signal` page.
