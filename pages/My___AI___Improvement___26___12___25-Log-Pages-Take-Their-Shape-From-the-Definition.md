logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-25 Fri]]
week:: 2026-W52

- ## Situation
	- codekiln keeps a log of the changes they ask agents to make to how agents work, one page per change, so they can review the week. The shape of a page is defined by the garden's entity definition, [[Logseq/Entity/AI/Improvement]], under `## Page shape`.
	- Agents write those pages by following the `log-agent-improvement` skill in codekiln's dotfiles, which every harness loads.
- ## Complication
	- On 2026-12-22, reviewing [codekiln/logseq-encode-garden#914](https://github.com/codekiln/logseq-encode-garden/pull/914), codekiln said a page "should use SCQA or something that helps us understand the full context and relevance. it's insufficient to say \"what changed,\" it's imperative to communicate to both humans and agents in plain language what led to this and why the actions taken are justified."
	- That pull request changed the entity definition to an SCQA shape, but the skill still carried its own copy of the old section list (`What changed`, `Why`, and so on). Agents follow the skill, so new pages would have kept the old shape.
- ## Question
	- How can the skill never disagree with the entity definition about what a log page contains?
- ## Answer
	- The skill no longer lists any page sections. It tells the agent to read the entity definition (this garden's `Logseq/Entity/AI/Improvement`, or the work garden's `Meta/Entities/AI Improvement.md`) and follow it, so the definition has one owner and a change to it reaches every new page.
	- A test fails if the skill stops pointing at a definition or names a page section such as `What changed` or `Situation`, so the copy cannot creep back.
	- The class of mistake: a skill that copies a list owned by another page. The copy goes stale the moment the owner changes, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]]. The instance here is the log page's section list.
- ## Where it lives
	- [codekiln/dotfiles#1068 fix(skills): log pages take their shape from the definition (#1067)](https://github.com/codekiln/dotfiles/pull/1068) rewrites the skill's "Write the page" step to point at the definition, and is the change this page logs.
	- [codekiln/dotfiles#1067 log-agent-improvement skill still writes the old page shape, not SCQA](https://github.com/codekiln/dotfiles/issues/1067) is the issue it closes, quoting codekiln's review comment.
	- [codekiln/logseq-encode-garden#914](https://github.com/codekiln/logseq-encode-garden/pull/914) is the definition change that made the skill stale.
- ## How it is checked
	- `test/log-agent-improvement.sh` in the dotfiles fails when the skill stops pointing at the definition or names a page section. It fails on the old skill. Whether an agent then writes the sections the definition names is not checked mechanically.
