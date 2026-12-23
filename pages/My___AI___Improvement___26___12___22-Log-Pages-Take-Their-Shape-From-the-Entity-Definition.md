logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## Situation
	- Each change codekiln asks an agent to make to how their agents work gets a log page under [[My/AI/Improvement]], so they can review the week's changes. [[Logseq/Entity/AI/Improvement]] is the entity definition: it says how a log page is named and which sections it holds.
	- Agents write those pages by following `log-agent-improvement`, a skill in codekiln's dotfiles that every harness loads on every computer.
- ## Complication
	- On 2026-12-22, [codekiln/logseq-encode-garden#914](https://github.com/codekiln/logseq-encode-garden/pull/914) changed the definition so a page opens as an SCQA, Situation, Complication, Question and Answer, because a page that said only what changed did not show what led to the change or why it was justified.
	- The skill held its own copy of the old section list, "What changed", "Why", "Where it lives" and "How it is checked", so agents kept writing the old shape after the definition changed: [codekiln/dotfiles#1067 log-agent-improvement skill still writes the old page shape, not SCQA](https://github.com/codekiln/dotfiles/issues/1067).
- ## Question
	- How does the skill stay in step with the definition the next time its page shape changes?
- ## Answer
	- The skill no longer lists a log page's sections. It points at each log's entity definition, this garden's [[Logseq/Entity/AI/Improvement]] under `## Page shape` and the work garden's own definition, and an agent reads the shape there before it writes the page. A change to the definition reaches every agent with no change to the skill.
	- The class of mistake: a second copy of a definition, which drifts the first time the source changes, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]]. Copying the SCQA list into the skill would have fixed this instance and drifted again.
- ## Where it lives
	- [codekiln/dotfiles#1068 log-agent-improvement takes a page's sections from the entity definition](https://github.com/codekiln/dotfiles/pull/1068) replaces the skill's section list with the pointer, extends its test, and archives the OpenSpec change `log-improvement-scqa-shape`, which updates the `log-agent-improvement-skill` spec.
- ## How it is checked
	- `test/log-agent-improvement.sh` in the dotfiles, run by the pre-commit hook whenever the skill changes, fails when the skill stops naming the definition's page or names a section such as `What changed` or `Situation`.
