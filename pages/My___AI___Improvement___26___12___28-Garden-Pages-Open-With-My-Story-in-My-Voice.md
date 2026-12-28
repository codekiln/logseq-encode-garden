logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-28 Mon]]
week:: 2026-W53

- ## Situation
	- Agents write many pages in this garden, such as the page for a tool in my dotfiles. [[My/Pref/Writing]] and its child pages say how I want text written, and [[My/AI/Rule/Writing]], which agents read at session start, points them there.
- ## Complication
	- Agents opened [[check-pr-ready]] with a definition written about me in the third person: "A command in codekiln's chezmoi dotfiles … that says whether a pull request is ready to bring to codekiln: its checks, conversation, mergeability and title conventions." I rewrote it as the story of the problem, in my voice: "I found that my agents were telling me to review MRs that were insufficiently mature; they … had merge conflicts or CI failures, had unresolved PR comments, etc. As a result, now my dotfiles install a script …".
	- 2026-12-28, to dot-manager, the managing agent of my dotfiles: "I revised these heavily to meet my rhetoric. Make a note that will improve AI writing in this garden going forwards w.r.t. these kinds of things on my behalf (across harnesses, not just for claude)". Of the bullet below that opening, which explained `check-pr-bar` with three *it*s in one sentence: "indecipherable".
	- Of the same pages, relayed by that managing agent: "This whole thing is so filled with unintentional double entendres and opportunities for misunderstanding." "Test case" read as any unit test, "bar" was a metaphor, and "decision" named three things.
	- On a Decision page's paragraph about two out-of-memory kills "on this Omarchy laptop", with the log that showed them and the folder that holds the captures: "I don't have an omarchy laptop yet. I have an omarchy desktop. this is an example of needless specificity", and "what's the point of this paragraph, even?"
	- On the same page's account of what happened, which opened with the general rule, then the effect, then the cause: "who do you think I am, christopher nolan? paint a chronological picture of a situation". On "both kills", the out-of-memory killer's word for what I saw as a warning: "in general, why are you talking about killing things".
- ## Question
	- What should every agent do differently when it writes a page in my garden, so that the page reads the way I would have written it?
- ## Answer
	- Open the page with the problem that made me build the thing, as a story, before any definition. Write as me, in the first person, and link my own page for a thing before the tool behind it. Name what the reader would see instead of a category noun. Call each thing by one name that a reader can't take for a more common meaning, and keep it. Keep only the details the point needs, and tell what happened and why the way a person would. Tell events in the order they happened, and say what the reader saw rather than a log's word for it. Name who acts, and repeat a name instead of *it*.
	- The class of mistake: agents write a garden page as an outside documenter, defining the thing in abstract nouns and naming me in the third person, where I tell the story of the problem in my own voice. [[check-pr-ready]] is the example, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]].
- ## Where it lives
	- [codekiln/logseq-encode-garden#1040 · Agents writing garden pages open with codekiln's story, in codekiln's voice](https://github.com/codekiln/logseq-encode-garden/pull/1040): every page below changes there.
	- [[My/Pref/Writing/Win the Reader's Trust/Persuade with Simple Narrative]]: open a page with the problem that made me build the thing, and tell events in order.
	- [[My/Pref/Writing/Write-Garden-Pages-in-My-Voice]]: the first person, and my own page before the tool's.
	- [[My/Pref/Writing/Be specific and explicit]], [[My/Pref/Writing/Give every sentence a subject that can do its verb]] and [[My/AI/Rule/How to Communicate Effectively With Me/Never make the reader resolve a reference]]: a new section or example each, from [[check-pr-ready]] and its Decision pages.
	- [[My/AI/Rule/How to Communicate Effectively With Me/Avoid Excessive Detail and Superfluous References]]: keep only the details the point needs.
	- [[My/Pref/Writing/Avoid Jargon, Especially Tech-speek]]: use the reader's word for an event.
	- [[My/AI/Rule/Writing]]: lists these pages for any agent that writes or revises a garden page, so agents in every harness read them at session start.
- ## How it is checked
	- There is no mechanical check yet. Whether an opening tells a story, or a sentence speaks as me, needs a reader to judge; `mise run prose:lint` catches only single words.
