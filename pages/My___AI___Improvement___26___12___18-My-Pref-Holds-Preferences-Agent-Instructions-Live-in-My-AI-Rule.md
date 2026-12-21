logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- Pages that tell agents what to do live under [[My/AI/Rule]], which every agent reads at startup; [[My/Pref]] holds only my preferences about things in the world. A pre-commit check flags a My/Pref page written to agents. The class: agent instructions filed where agents don't read them at startup.
- ## Why
	- On 2026-12-18 I asked that My/Pref hold only my preferences and that instructions for agents live under My/AI/Rule.
- ## Where it lives
	- [logseq-encode-garden#799 Keep My/Pref for preferences; move agent instructions to My/AI/Rule](https://github.com/codekiln/logseq-encode-garden/pull/799) drops, moves and splits the pages, and updates `logseq-core` and the `logseq-pref` skill.
- ## How it is checked
	- `mise-tasks/logseq/check-my-pref-audience`, run by Lefthook in this garden.
