see-also:: [[My/AI/Rule/A-Question-Names-What-Each-Code-Part-Is-and-Whether-It-Exists]], [[My/AI/Rule/How to Communicate Effectively With Me/A pointer carries a link, an id with a slug, and a reason]]

- Before you ask me to decide how something should behave, show a real example of what I would see under each option. Check the example against the files, the git history and the running program. Never invent it.
- [[My Note]] [[2026-12-15 Tue]]
	- An agent asked me three times whether the lsg site's Hierarchy should list namespace levels that have no file. The first time it gave no example, the second time it invented one, and the third time it repeated a claim about Logseq I had already disproved in front of it. I need careful examples to answer this kind of thing, and I shouldn't have to type them twice.
- # What a good example has
	- The real page, by name, with a link.
	- What the reference program shows for it today, cited: a screenshot, an observation of mine with its date, or source code with file and line.
	- What each option would show for the same page.
	- Your recommendation and its reason.
- # Before trusting an observation or the code
	- Confirm both are on the same revision. In the case above, my Mac's Logseq showed 2 Hierarchy rows and Logseq's source and a fresh build showed 6. My Mac's checkout was out of date; after a `git pull` it showed 6 too. Ask which version and which commit each side is on before calling either one wrong.
- # When I've already answered
	- Find the earlier discussion first: this garden, the issue, the session transcript. Cite it, and don't ask again.
