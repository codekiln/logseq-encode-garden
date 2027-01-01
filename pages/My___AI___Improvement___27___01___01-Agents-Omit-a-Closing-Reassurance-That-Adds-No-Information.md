logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2027-01-01 Fri]]
week:: 2026-W53

- ## Situation
	- Agents read my writing preferences through the `write-for-codekiln` skill before they write anything I'll read. [[My/AI/Rule/State the Positive]] covers negatives, and says to keep one only when the reader is likely to believe the opposite.
- ## Complication
	- On 2026-12-31 I said that a closing sentence of an agent's report added no information. It reassured in absolute negatives ("nothing was deleted") when nobody had asked. The page had no case of a closing reassurance, only of a negative inside a sentence.
- ## Question
	- How does an agent avoid ending a paragraph on a reassurance nobody asked for?
- ## Answer
	- An agent ends a paragraph on the last fact the reader needs. It keeps a reassurance only when the reader asked or would likely fear the opposite.
	- The rule fixes a class of mistake: a last sentence that answers a question nobody asked. "Nothing was deleted" is the example, and the page carries an anonymized before and after.
- ## Where it lives
	- [codekiln/logseq-encode-garden#1151 · Omit a closing reassurance that adds no information](https://github.com/codekiln/logseq-encode-garden/pull/1151): the pull request that adds the section and this page.
	- [[My/AI/Rule/State the Positive]], section "Omit a closing reassurance that adds no information".
- ## How it is checked
	- No mechanical check yet. Whether a reassurance answers a question depends on what the reader asked, which takes a reader's judgment.
