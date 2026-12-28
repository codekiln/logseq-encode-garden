logseq-entity:: [[Logseq/Entity/Definition]]
see-also:: [[My/AI/Improvement]], [[My/AI/Rule/Suggest-Fixes-That-Reach-Every-Agent]], [[My/AI/Rule/Fix-the-Class-Not-the-Instance]]

- # AI Improvement
	- In this garden, **AI Improvement** pages model one change [[Person/codekiln]] asked an agent to make to how their agents work, such as a rule, skill, hook, memory, setting or workflow, recorded so the week's changes can be reviewed.
	- ## What counts as an instance
		- A change codekiln asked for that alters what an agent does, in any repository, once its pull request has merged.
		- Not an instance: a typo or link fix, a pull request that only syncs and archives an OpenSpec change, or a change codekiln didn't ask for.
		- An improvement that affects only codekiln's work goes in their private work garden instead, never here. This garden is public.
	- ## Naming
		- `My/AI/Improvement/<YY>/<MM>/<DD>-<Title>`, dated the day the change merged, following [[Logseq/Best Practice/Utilize Date Namespacing Under Entity Name]] and [[My/Principle/Referential-Transparency]]. The title names what now works differently, as in [[My/AI/Improvement/26/12/18-Rumdl-Config-Skips-Logseq-Pages]].
	- ## Frontmatter
		- Mark an instance with `logseq-entity:: [[Logseq/Entity/AI/Improvement]]`.
		- Its `date::` is the journal page of the day the change merged, as `[[2026-12-18 Fri]]`.
		- Its `week::` is the ISO week of that day, as `2026-W51`, the value `date +%G-W%V` prints.
	- ## Page shape
		- The page opens as an SCQA, in plain language, so a person or an agent who knows nothing of the change can tell what led to it and why it is justified. Saying only what changed is not enough (codekiln, review of [codekiln/logseq-encode-garden#914](https://github.com/codekiln/logseq-encode-garden/pull/914), 2026-12-22). H2 blocks, each with child bullets:
			- A `## Situation` block: the setting before the change, with what each tool or term is.
			- A `## Complication` block: what went wrong or was missing, with the evidence, and codekiln's words where they exist, with the time they said them.
			- A `## Question` block: the question the change answers, in one sentence.
			- A `## Answer` block: what an agent now does differently, why that is justified, and the class of mistake it fixes, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]].
			- A `## Where it lives` block: each pull request, commit, rule, skill or page that carries the change, as a link with its id and title and a reason.
			- A `## How it is checked` block: the test, hook, CI job or scripted agent run that shows it holds, or a sentence saying there is no mechanical check yet.
		- Each new page also gets a line under its week on [[My/AI/Improvement]].
	- ## Who writes it
		- The agent that made the change, following the `log-agent-improvement` skill from codekiln's dotfiles, which every harness on every computer loads.
