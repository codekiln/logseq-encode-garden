logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- An agent asked for a ChatGPT Deep Research report follows one garden page from the prompt in Chrome to the filed report: [[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]]. The skill `chatgpt-deep-research` only names that page, the report's entity type and its mise task.
- ## Why
	- codekiln on [[2026-12-19 Sat]]: "I've now had claude do this a dozen times, of initiating in chatgpt.com a chat-based deep research, waiting for it to come back, then importing it", and "this is a perfect example of why I want all my agent instructions to be in logseq as much as possible".
	- Only the import was written down, in a skill file. Each run worked out the Chrome steps again.
- ## Where it lives
	- [logseq-encode-garden#814 Make ChatGPT Deep Research a garden system](https://github.com/codekiln/logseq-encode-garden/pull/814) adds the pages, the task and the pointer skill.
	- [[Logseq/Entity/ChatGPT/Deep-Research/Report]] declares [[ChatGPT/Deep-Research/mise/Task/footnotes]] with `entity-tasks::`.
	- [[My/Entity/System/Q/Is-ChatGPT-Deep-Research-Part-of-a-System]] explains how the parts fit.
- ## How it is checked
	- `mise run chatgpt:deep-research:footnotes` was run on a past report's exports and restored 41 URL footnotes. The `rulesync-check` hook fails when the generated skill copies differ from `.rulesync/`. No mechanical check covers the Chrome steps yet; the next Deep Research run is the test.
