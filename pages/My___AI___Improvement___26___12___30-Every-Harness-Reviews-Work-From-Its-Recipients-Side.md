logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-30 Wed]]
week:: 2026-W53

- ## Situation
	- [[My/AI/Rule/Walk-Through-It-as-the-Recipient-Before-and-After-Building]] asks for two reviews of anything an agent makes for a person to read or use: a model of the recipient before the design, and a walk through the built thing, as that person, by a reviewer who didn't build it.
	- [[My/AI/Improvement/26/12/30-Agents-Walk-Through-What-They-Make-as-the-Recipient]] logs that rule.
	- Agents read that rule at the start of a session, but nothing at the moment of building told them how to run the reviews from a terminal: how to take a phone-width screenshot, who reviews in a harness with no subagent tool, or where the findings go.
- ## Complication
	- In my shared messenger Yo My Jo, a page passed every test and still opened on raw YAML before the message a reader came for. Its lane worked out recipient reviews for that one project, in [albion-house/matadorian-codekiln-messenger#186 · Require recipient-centered UX review for human-facing changes](https://github.com/albion-house/matadorian-codekiln-messenger/issues/186). Every other project and harness still had only the rule's text.
	- I asked for the general version in [codekiln/dotfiles#1239 · make recipient-centered design and review a portable agent skill](https://github.com/codekiln/dotfiles/issues/1239).
- ## Question
	- How does an agent in any harness run both recipient reviews on what it builds, without adding a step where I approve them?
- ## Answer
	- A global skill, `walk-through-as-the-recipient`, now reaches Claude Code, Codex and Copilot CLI. When a task's result is for a person, the agent writes the recipient model before designing, builds a made-up fixture with the awkward cases, captures screenshots at 390 and 1440 pixels or the rendered text, and hands the walk to a reviewer subagent with a short brief that holds only the recipient model, the task and the evidence. A harness with no subagent tool asks its managing agent for a reviewer worker.
	- The findings and the second walk go under `## Recipient walkthrough` in the pull request. I'm brought only a finding whose fix is my call. A real person's details stay in the private record; public places name only their role.
	- `write-for-codekiln` sends a page, report or drafted message that is the task's result to the new skill too.
	- The class of mistake it fixes: judging work by whether its tests pass, when the person it is for would still be stopped by it.
- ## Where it lives
	- [codekiln/dotfiles#1256 · agents review work from its recipient's side](https://github.com/codekiln/dotfiles/pull/1256) adds the skill and its reviewer brief, and its description holds the walkthrough of a synthetic tool-library page that the skill was tried on.
	- The skill: `chezmoi/dot_aiglobal/dot_rulesync/skills/walk-through-as-the-recipient/SKILL.md` in my dotfiles.
- ## How it is checked
	- `test/walk-through-as-the-recipient-generation.sh` in my dotfiles generates the global config into a fresh home and fails unless each harness gets the skill and its brief, the skill's name and description load, and the global rule and `write-for-codekiln` point to it. The pre-commit hook runs it.
	- Whether an agent runs the reviews has no mechanical check yet.
