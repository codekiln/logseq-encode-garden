see-also:: [[My/AI/Rule/Logseq]], [[Logseq/Pref/Page/Name]]

- A page's Logseq path translates directly to its URL on the static site that [[Person/codekiln/GitHub/logseq-gardener]] publishes from this garden. The page name, the file name in `pages/` and the published URL match, apart from `/` becoming `___` on disk, so knowing one is enough to write the others. This is [[My/Principle/Referential-Transparency]].
- Every page's name follows that principle and [[My/Pref/Logseq/Namespaces/Should-be/Slugified]]: hyphens in place of spaces, Title Case kept, as in `Referential-Transparency`, and no characters Logseq percent-encodes.
- An agent that creates a page names it this way. An agent working on a page whose name breaks the convention renames the page, its namespace children and every link to them in the same change, without asking.
- [[My Note]] [[2026-12-15 Tue]]
	- agents should not ask me whether to convert names that have spaces to hyphens. Instead, they should just do it. I want it to be eventually consistent with my priorities over time.
	- it's not just about spaces and hyphens. The principle here is referential transparency, or maybe referential consistency. I want to make it so that the logseq path translates to the URL when the static site version that's published by logseq Gardener is available on the web.
