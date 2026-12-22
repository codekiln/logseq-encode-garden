logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- No harness offers the `codekiln-review` skill any more, and no rule, memory or routine sends an agent to run a review round on an open pull request before asking codekiln to look. The agent that wrote the text checks it against codekiln's rules and writing preferences before it pushes. The class: a writing check placed after CI, where each round costs a push, a wait and a fresh context, instead of in the writing agent's own session.
- ## Why
	- On [[2026-12-22 Tue]], relayed from codekiln's words in a worker's pane: the skill puts CI in the middle of a process that should be one agent, perhaps with an adversarial agent, converging on their style, and it uses far too much context. They want a writing skill that runs before CI instead; a CI-layer review may come back only once that exists and matches their perspective.
- ## Where it lives
	- [dotfiles#1021 retire the codekiln-review skill](https://github.com/codekiln/dotfiles/pull/1021), for [issue 1013](https://github.com/codekiln/dotfiles/issues/1013), removes the skill's source, lists its generated copies for removal on the next tend, retires its spec and drops the print-mode test's exception that named it. Its design records each pointer found and why it changed.
	- [[My/AI/Continual-Learning-Policy]] and [[My/AI/Rule/Fix-the-Class-Not-the-Instance]] no longer count the skill among the running loops and checks, and [langstar#862 drop the codekiln-review step from the ready checklist](https://github.com/codekiln/langstar/pull/862) takes it out of langstar's ready checklist.
	- [[Idea/Preferences-That-Earn-Interest]] records the writing skill that runs before CI as an idea in progress, not yet asked for.
	- The skill's comments, the replies in its threads and codekiln's reactions are kept in two private inventories, one for home and one for work, with the skill's last version at [dotfiles commit 9f6a7053](https://github.com/codekiln/dotfiles/tree/9f6a7053bddf5e0cd4c1a0a103c1d5049faffc30/chezmoi/dot_aiglobal/dot_rulesync/skills/codekiln-review).
- ## How it is checked
	- The `.chezmoiremove` entries remove the skill from Claude Code, Codex CLI and Copilot CLI on the next `tend-dotfiles`, and a session's skill list shows it gone. Nothing mechanical stops a new rule from sending agents to a review round after CI.
