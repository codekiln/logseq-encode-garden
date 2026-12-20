logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- Any agent can build or refresh a day's [[Logseq/Entity/Unfinished/Log]] page, such as [[Unfinished/Log/26/12/20-Sun]]: what I started that day and left unfinished, most recently touched first, each with a link, a short quote, what I was doing and how to pick it back up. The day's journal links to it in one line.
- ## Why
	- [[2026-12-20 Sun]]: "I'd really love it if there was a short list of things that I started and didn't finish. … I want this to be more like a heads-up display … Ideally, it would be kind of in chronological order of when I last worked on that thing, and it would have all the context necessary for me to kind of return to that thing."
	- My writing leaves trailing sentences and empty bullets across several pages a day, and nothing gathered them in one place.
- ## Where it lives
	- [[Logseq/Entity/Unfinished/Log]] defines what counts, the page name and shape, and that private-garden writing stays out.
	- [logseq-encode-garden#870 Add a daily Unfinished Log of what codekiln started and left unfinished](https://github.com/codekiln/logseq-encode-garden/pull/870) adds the type page, today's page and the `unfinished-log` skill, whose `candidates.py` lists my own uncommitted and committed lines that trail off, empty bullets and TODOs, DOING items with no follow-up, headings with no body and new terms with no page.
- ## How it is checked
	- No mechanical check yet. The script prints each candidate with its signal and source, so a run shows what a refresh would consider.
