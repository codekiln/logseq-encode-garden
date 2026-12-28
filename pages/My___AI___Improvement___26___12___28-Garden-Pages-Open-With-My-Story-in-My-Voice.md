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
	- An agent first wrote these preferences as a list of steps, with a glossary of words for the check-pr-ready pages. I said: "I gave you some writing expectations, and somehow it turned into 'when we're working on this project, specifically avoid these words.' ... I asked you to describe a waldorf salad and you gave me instructions that a robot could execute about how to slice grapes, walnuts and raisins."
- ## Question
	- What should every agent do differently when it writes a page in my garden, so that the page reads the way I would have written it?
- ## Answer
	- The writing preferences now describe the writing I want, the way I'd describe it to a person, each with one before and after from these pages. A page about my own work opens with the problem that made me build the thing and tells what happened in order. It speaks as me. It names the case I'd see, keeps one name for each thing, uses my word for what I saw, and leaves out details I don't need.
	- The class of mistake: agents write a garden page as an outsider documenting a system, where I tell the story of a problem in my own voice. [[check-pr-ready]] is the example, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]].
- ## Where it lives
	- [codekiln/logseq-encode-garden#1040 · agents write garden pages as codekiln's story](https://github.com/codekiln/logseq-encode-garden/pull/1040): every page below changes there.
	- [[My/Pref/Writing/Win the Reader's Trust/Persuade with Simple Narrative]]: open with the problem that made me build the thing, and tell what happened in order.
	- [[My/Pref/Writing/Write-Garden-Pages-in-My-Voice]]: write as me.
	- [[My/Pref/Writing/Be specific and explicit]]: name the case I'd see, and keep one name for each thing.
	- [[My/Pref/Writing/Give every sentence a subject that can do its verb]] and [[My/AI/Rule/How to Communicate Effectively With Me/Never make the reader resolve a reference]]: an example each, from [[check-pr-ready]].
	- [[My/AI/Rule/How to Communicate Effectively With Me/Avoid Excessive Detail and Superfluous References]]: tell me what happened and why, as a person would.
	- [[My/Pref/Writing/Avoid Jargon, Especially Tech-speek]]: use my word for what I saw.
	- [[My/AI/Rule/Writing]]: lists these pages, so agents in every harness read them at session start.
- ## How it is checked
	- There is no mechanical check yet. Whether a page tells a story in my voice needs a reader to judge; `mise run prose:lint` catches only single words.
