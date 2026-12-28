logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-28 Mon]]
week:: 2026-W53

- ## Situation
	- My writing preferences live in this garden, under [[My/Pref/Writing]] and [[My/AI/Rule/How to Communicate Effectively With Me]]. Agents write many kinds of documents for me: garden pages, Decision pages, issues, pull request descriptions, commit messages and reports in chat. Each skill in my dotfiles that writes one of them pointed to my preferences in its own way, or not at all.
- ## Complication
	- On 2026-12-28 I sent a Decision page back unread: "in the same sense that many prs are not ready for my attention, [this page] is not ready for my attention. it's too full of grammar knots, lack of storytelling, jargon, especially needless jargon, etc." That afternoon I returned a garden pull request's Decision pages a dozen times for the same kinds of fault.
	- The first fix added a review by a fresh reader to Decision pages alone. I turned it down: "This seems like a one-off fix / band-aid. I don't like the idea that we are going to have one set of rules for decision pages, and another set of skills for authoring everything else. ideally, we'd have a skill or a plugin for AI writing that just improved over time, rather than continually throwing bad writing at a filter that says it's bad."
- ## Question
	- How does every agent write well for me from the start, and get better each time I send writing back?
- ## Answer
	- One skill, `write-for-codekiln`, reaches Claude Code, Codex and Copilot CLI. Before an agent writes anything I'll read or send, it reads my writing preferences here, rereads its text once against them, and runs `prose:lint`. The skill copies none of the preferences, so they have one source.
	- When I send writing back, the agent names the class of mistake and adds it to the preference page that covers it, with my words as the example, and logs it here. A word that is wrong everywhere goes on [[My/AI/Rule/How to Communicate Effectively With Me/Words and Phrases to Avoid]], which `prose:lint` checks. The next agent reads the new preference before it writes.
	- The skills that write Decision pages, drafted messages, log pages, pages, commits and pull requests use it. The class of mistake it fixes is a writing rule kept for one kind of document while every other kind goes without it.
- ## Where it lives
	- [codekiln/dotfiles#1172 · one writing skill for all agent writing](https://github.com/codekiln/dotfiles/pull/1172): the `write-for-codekiln` skill, the skills and global rule that point to it, and the removal of the Decision-page review, for [codekiln/dotfiles#1167](https://github.com/codekiln/dotfiles/issues/1167).
	- [[My/AI/Rule/Writing]] names the skill and how my objections become preferences.
- ## How it is checked
	- `test/write-for-codekiln-generation.sh` in my dotfiles checks that every harness gets the skill, that the global rule and the skills that write point to it, and that the Decision-page review is gone. Whether a piece of writing reads well takes a reader's judgment; the words on the words-to-avoid page are checked by `prose:lint`.
