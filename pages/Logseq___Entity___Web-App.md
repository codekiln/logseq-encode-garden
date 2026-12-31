logseq-entity:: [[Logseq/Entity/Definition]]
see-also:: [[Knowledge/Garden/Idea/Path-Hierarchy-of-Addressable-Objects]], [[UX/Pattern/Small-Web-Apps]]

- # Web App
	- In this garden, **Web App** pages model an interactive static web app that has its own path in the garden: HTML, CSS, JavaScript and data files that run in a browser with no server of their own.
	- ## What counts as an instance
		- An app made to be used: a calculator, an interactive board, a small game, or a planning tool such as a roadmap, a timeline or a task board.
		- Two kinds have their own definitions, which extend this one: [[Logseq/Entity/Web-App/Prototype]] and [[Logseq/Entity/Web-App/Component-Catalog]].
		- Not an instance:
			- A published site someone else made, notable for itself → [[Logseq/Entity/Website]].
			- A codebase or tool with its own repository → [[Logseq/Entity/Software/Project]].
			- A single file attached to a page → [[Logseq/Entity/Asset]].
			- A diagram → [[Logseq/Entity/Diagram]], even when the site draws it with JavaScript.
	- ## Naming and placement
		- The page sits beneath the subject the app serves, at `<Subject>/Web-App/<Name>`. `<Name>` is a short Title Case phrase joined by hyphens, per [[My/Principle/Referential-Transparency]].
		- An app that serves no one subject sits at `Web-App/<Name>`.
		- The page's path is the app's address. Where the published site serves the app from a folder in the garden, the folder takes the page's file name; where the app is hosted elsewhere, such as a [[Claude/Artifact]], the page's H1 links it there.
	- ## Finding and deduplicating
		- Check `<Subject>/Web-App/`, `Web-App/`, the subject's other children, and page bodies that mention the app's URL. Classify the result as existing, similar or new.
	- ## Frontmatter
		- Set `logseq-entity:: [[Logseq/Entity/Web-App]]` to mark an instance.
		- Set `date-created::` to the day the app first ran, as a journal date link.
		- Shared frontmatter conventions live on [[Logseq/Frontmatter]].
	- ## Page shape
		- **H1** — the app's name, linked to where it runs.
		- **First line** — what a person does with the app, in one sentence.
		- **Sections** as the app needs: what it shows, where its data comes from, and the [[Logseq/Entity/UX/Pattern]] pages it follows.
		- Comments on the app are [[Logseq/Entity/Annotation]]s.
