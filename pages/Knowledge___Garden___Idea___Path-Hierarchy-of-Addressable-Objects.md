date-created:: [[2026-12-31 Thu]]
see-also:: [[Knowledge/Garden]], [[Logseq/Entity/Garden]], [[Person/codekiln/GitHub/logseq-gardener]], [[My/Pref/Dev/Tool/logseq-gardener/Parity-With-Logseq]], [[My/Principle/Referential-Transparency]], [[W3C/Web-Annotation-Data-Model]], [[UX/Pattern/Feature-Flag-Control]]

- # Path Hierarchy of Addressable Objects
	- More and more of what I make to think with is something other than a page of Markdown: a small web app that tries an idea, a clickable prototype of a screen, a diagram with more in it than a Mermaid code fence holds, a board for planning a project. Each of these lives outside my gardens today, at a URL unrelated to the page that talks about it. When someone comments on one, the comment lands in a chat or a hosting service, and my garden never sees it.
	- In the long run I want a knowledge garden to be a path hierarchy of addressable objects. A Logseq page is one kind of object. A web app, a prototype, a diagram or a planning tool is another, and each sits at a path in the same hierarchy as the pages around it. The path is the object's address: per [[My/Principle/Referential-Transparency]], one path names the object's file in the garden and its URL on the published site.
	- ## Kinds of objects
		- A Logseq page, as today.
		- An interactive static web app: HTML, CSS and JavaScript that run in the browser, served at the app's path. [[Logseq/Entity/Web-App]] defines it.
		- A clickable prototype: a web app made to answer a design question. [[Logseq/Entity/Web-App/Prototype]] defines it.
		- A component catalog, such as a [Storybook](https://storybook.js.org/), which shows each part of an interface in each of its states. [[Logseq/Entity/Web-App/Component-Catalog]] defines it.
		- A rich diagram, kept as source text the garden can diff and drawn as a picture on the site. [[Logseq/Entity/Diagram]] defines it.
		- A planning tool, such as a board or a timeline: a web app whose data is the plan, modeled by [[Logseq/Entity/Web-App]].
	- ## Discussion anchored to a revision
		- A comment on an object names the object, the revision the commenter saw, and, when it is about one part, that part: a quoted passage, one bullet of a page, a screen of a prototype, a node of a diagram. When the object changes later, the comment still shows what it was about and which version it read.
		- [[Logseq/Entity/Annotation]] defines this kind of comment, using the target, selector and state of the [[W3C/Web-Annotation-Data-Model]].
	- ## Where Logseq Gardener fits
		- Logseq Gardener, [[Person/codekiln/GitHub/logseq-gardener]], whose command is `lsg`, stays parity-first: it does what [[Logseq]] does, inside Neovim and in the browser, per [[My/Pref/Dev/Tool/logseq-gardener/Parity-With-Logseq]]. It builds none of the objects on this page for now.
		- A later garden system of my own can build this object model on what Logseq Gardener teaches me: how to parse and index a garden, how to publish it, and how to edit it from Neovim.
	- ## Earlier pieces of this idea
		- [[Person/codekiln/GitHub/logseq-gardener/Idea/Garden-Hosts-Static-Sites]] - a garden that holds small static sites beside its pages, and a bullet that names its own renderer.
		- [[Person/codekiln/GitHub/logseq-gardener/Idea/Custom-Block-and-Static-Site-Rendering]] - embedded web apps on garden pages, and renderers chosen by page frontmatter.
		- [[Person/codekiln/GitHub/logseq-gardener/Idea/Comment-on-a-Page-in-a-Page-Beside-It]] - comments saved in a page beside the one they discuss, found again after the text changes.
		- [[Idea/Site-First-Game-Design-Garden]] - a garden where the thing after each note is something I can play.
		- [[AI/App/Idea/Threadgarden/Problem/Garden-First-Agent-Conversation]] - conversations with agents that happen in the garden and stay there.
