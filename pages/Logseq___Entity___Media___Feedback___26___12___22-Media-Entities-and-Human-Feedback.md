logseq-entity:: [[Logseq/Entity/Feedback/Human]]
status:: open
asked-by:: `media-entities-and-feedback` in [[Claude Code]], a worker under `encode-manager-26-12-20-mon`
date:: [[2026-12-22 Tue]]

- # Review the media entities and the Human Feedback entity
	- ## Situation
		- On [[AI/App/Idea/Threadgarden/Problem/Garden-First-Agent-Conversation]] you wrote about "the blade runner show that recently launched on amazon video" and "the longer lineage of the blade runner franchise". You asked for those words to link to real entities, and for a page like this one for reviewing work an agent designs for you.
	- ## Complication
		- The garden had [[Logseq/Entity/Movie]] and nothing for a TV show, a streaming service or a franchise. You weren't sure "franchise" was the right word, since Star Wars has a main film series, films outside it and TV shows, and McDonald's is a franchise too.
		- [[Logseq/Entity/Decision/Human]] covers a call you make before an agent acts. It has no place for reviewing work already done.
	- ## Question
		- Do these definitions name things the way you would, so that you can link a show, a service or a franchise without stopping to think?
	- ## What I made
		- Your side-note now links [[TV/Show/26/Blade-Runner-2099]], [[Prime-Video]] and [[Blade-Runner]]. Your wording is unchanged, including "void-conf test", which the franchise page names as the Voight-Kampff test.
		- Entity definitions for those pages: [[Logseq/Entity/TV/Show]], [[Logseq/Entity/Media/Streaming-Service]] and [[Logseq/Entity/Media/Franchise]]. [[Logseq/Entity/Movie]] is unchanged apart from pointing at them.
		- [[Logseq/Entity/Feedback/Human]], the definition this page is the first instance of.
	- ## Review these
		- [[Logseq/Entity/Media/Discussion]]: the reasoning for every media choice, including the comparison of "franchise", "media franchise", "series" and "universe". Read this one if you read only one.
		- [[Blade-Runner]]: a franchise page. Check that it is what you meant by "the blade runner franchise".
		- [[TV/Show/26/Blade-Runner-2099]]: a show page. Check the name and the facts: eight episodes, released on Prime Video on November 25, 2026.
		- [[Logseq/Entity/Feedback/Human]]: the shape of this page. [[Logseq/Entity/Feedback/Human/Discussion]] compares it with Human Decision, OpenSpec and Threadgarden.
	- ## Questions
		- ### Is "media franchise" the right name, with the franchise page at the bare name?
			- I chose [[Logseq/Entity/Media/Franchise]] for the entity and [[Blade-Runner]] for the page. "Media franchise" is the reference works' term for a body of works made from one original, and the `Media/` segment tells it apart from a business franchise like McDonald's. "Universe" names the fictional world, which the franchise page describes in its About section. "Series" is one ordered run inside a franchise, which [[Logseq/Entity/Series]] already models.
			- A different answer would rename the definition. The page [[Blade-Runner]] keeps its name whichever word you pick.
			- [[codekiln]]
		- ### Should a film or show link its franchise, or live under it?
			- I chose linking: [[TV/Show/26/Blade-Runner-2099]] carries `part-of:: [[Blade-Runner]]` and keeps a name that every show shares, `TV/Show/<YY>/<Title>`. The franchise page lists its works.
			- Nesting would name it `Blade-Runner/TV/Show/26/Blade-Runner-2099`. The franchise's namespace would then list every work, and shows inside a franchise would be named differently from shows outside one.
			- [[codekiln]]
		- ### Is `TV/Show` the right home for a streaming series?
			- I chose `TV/Show/<YY>/<Title>`, matching `Movie/<YY>/<Title>`. I avoided "Series", which in this garden means an ordered run of anything. Episodes would sit beneath the show as `S1/E3-<Title>`, and they have no entity definition until the garden holds a first episode page.
			- A different answer would rename [[Logseq/Entity/TV/Show]] and the one show page.
			- [[codekiln]]
		- ### Should a streaming service be its own entity, apart from Company?
			- I chose [[Logseq/Entity/Media/Streaming-Service]], following [[Logseq/Entity/Music/Label]]: [[Prime-Video]] is the service a show is released on, and Amazon, the company, would be a separate page. A company that is also its service, such as Netflix, carries both entities on one page.
			- The alternative is to mark [[Prime-Video]] as a [[Logseq/Entity/Company]] and drop the new definition.
			- [[codekiln]]
		- ### Does this page work as a way to review an agent's design?
			- I chose a short SCQA, links to what to review, at most five questions with your answer slot under each, then your general feedback and the outcome at the bottom. Answering under each question follows the Threadgarden trial's nested replies. The page keeps fixed sections so that every feedback page reads the same way.
			- If the shape works, the next step is a skill and a rule that have every harness use it, as `bring-codekiln-a-decision` does for decisions. I haven't made those.
			- [[codekiln]]
	- ## My Feedback
		- [[codekiln]]
	- ## Outcome
		-
