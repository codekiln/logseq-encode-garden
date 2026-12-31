logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- Agents read my writing preferences through the `write-for-codekiln` skill before they write anything I'll read. [[My/Pref/Writing/Be specific and explicit]] covers words a reader could take two ways, and [[My/AI/Rule/State the Positive]] covers negatives and "X, not Y" sentences.
- ## Complication
	- On 2026-12-31 I sent back two sentences an agent wrote for one of my projects. "with hidden headings and zero counts by default" left me unsure whether "hidden" covered the zero counts. "It never changes who can open the site" answered a question nobody had asked. Neither page had a case of either mistake, so the next agent had nothing to catch them with.
- ## Question
	- How does an agent avoid a shared word that leaves the reader guessing which items it covers, and a negative that denies a belief nobody holds?
- ## Answer
	- When a list shares a describing word or a negative and the reader could take it more than one way, an agent writes each requirement as its own sentence with its own verb and says whether it holds by default or always. An agent keeps a negative only when the reader would likely believe the opposite or changes what the reader decides.
	- Each rule fixes a class of mistake. In the first, the reader has to guess which items in a list a shared word covers. In the second, the writer denies a belief no reader holds. Each page now carries an anonymized before and after.
- ## Where it lives
	- [codekiln/logseq-encode-garden#1126 · anti-style examples for shared-modifier scope and unprompted negatives](https://github.com/codekiln/logseq-encode-garden/issues/1126): my request.
	- [codekiln/logseq-encode-garden#1128 · two examples of words that mislead](https://github.com/codekiln/logseq-encode-garden/pull/1128): the pull request that adds both sections and this page.
	- [[My/Pref/Writing/Be specific and explicit]], section "Say which items a shared word covers", and [[My/AI/Rule/State the Positive]], section "Write a negative only for a mistake the reader is likely to make".
	- [[My/AI/Rule/Writing]] lists the new section among the pages to start with.
- ## How it is checked
	- No mechanical check yet. Both mistakes depend on what a reader would believe, which takes a reader's judgment; `prose:lint` checks only single words and phrases.
