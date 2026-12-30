logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-29 Tue]]
week:: 2026-W53

- ## Situation
	- My writing preferences already asked for plain language on [[My/Pref/Writing/Use-Plain-language]]: common words, the main point first, and a technical term explained the first time it is used. [[My/AI/Rule/How to Communicate Effectively With Me]] is the page every agent reads before it writes to me, and it pointed to my writing preferences only as a group.
	- [[My/AI/Rule/How to Communicate Effectively With Me/Words and Phrases to Avoid]] already listed "gate" as a word to replace with what actually runs.
- ## Complication
	- On 2026-12-29 agents sent me replies built from names they had picked while working, such as "readiness check", "a local gate command", "a check over the garden pages" and "local readiness gate". I couldn't tell what any of them would run or who would run it.
	- I had already said that "'check,' 'gate,' 'test,' etc are too vague." Banning one word at a time didn't help, because an agent just picked another name. After those replies I said, in encode-manager's pane: "Please always and forever explain things to me in plain, simple language."
- ## Question
	- How does an agent explain a thing to me so I understand it without having watched the agent work?
- ## Answer
	- An agent now says what happens: who or what does it, what it does, and what I would see. Before it sends me anything, it reads each noun and asks whether I would know what it is without having watched its session, and replaces any I wouldn't with the command or person that acts and what they do. A name worth keeping is explained in the sentence that first uses it.
	- The class of mistake is an agent explaining a thing with its own working names for it instead of what happens. A list of banned words catches one name at a time; this rule catches any name the agent coined, so "gate" is only the example.
- ## Where it lives
	- [codekiln/logseq-encode-garden#1078](https://github.com/codekiln/logseq-encode-garden/pull/1078) "📝 docs(writing): agents explain what happens in plain words": the pull request that carries the change.
	- [[My/Pref/Writing/Use-Plain-language]], section *Say what happens, not your name for it*: the rule, with the replies I read as the before and a rewrite as the after. The page was renamed from `Use Plain language` so its name, file name and URL match.
	- [[My/AI/Rule/How to Communicate Effectively With Me]]: its second line now points every agent to that section.
- ## How it is checked
	- `mise run prose:lint` catches the words already on [[My/AI/Rule/How to Communicate Effectively With Me/Words and Phrases to Avoid]], such as "gate". No mechanical check catches a name an agent coins on the spot; the `write-for-codekiln` skill has the agent reread its text against these pages before I see it.
