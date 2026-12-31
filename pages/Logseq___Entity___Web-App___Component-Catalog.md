logseq-entity:: [[Logseq/Entity/Definition]]
logseq-entity-hierarchy-type:: [[Logseq/Entity/Hierarchy/Frontmatter/Type/extends]]
see-also:: [[Knowledge/Garden/Idea/Path-Hierarchy-of-Addressable-Objects]]

- # Component Catalog
	- In this garden, **Component Catalog** pages model a [[Logseq/Entity/Web-App]] that shows each part of an interface, such as a button, a card or a form, in each of its states, so people can review the parts apart from the screens that use them.
	- ## What counts as an instance
		- One published build of a catalog, such as a [Storybook](https://storybook.js.org/), for one interface.
		- Not an instance: the catalog tool itself, which is a [[Logseq/Entity/Software/Project]]; a design system written as prose and pictures, with nothing running.
	- ## Naming and placement
		- The page sits beneath the interface it catalogs, at `<Interface>/Component-Catalog`. An interface with more than one catalog names each: `<Interface>/Component-Catalog/<Name>`.
	- ## Frontmatter
		- Set `logseq-entity:: [[Logseq/Entity/Web-App/Component-Catalog]]` to mark an instance. Everything else follows [[Logseq/Entity/Web-App]].
	- ## Page shape
		- **H1** — links the published catalog.
		- **Sections** — the catalog's groups of components, each linking its place in the catalog, and the revision of the interface the catalog was built from.
