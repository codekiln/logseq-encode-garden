logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2027-01-01 Fri]]
week:: 2026-W53

- ## Situation
	- An idea page in this garden is named `<Subject>/Idea/...`, with the subject taken from what the idea is about, per [[Logseq/Entity/Idea]].
	- After agents filed two ideas under the wrong subject on [[2026-12-28 Mon]], a pre-commit hook named `logseq-idea-subject` was added: a new idea page had to link `[[<Subject>]]` or a page under it, or the commit failed. A CI step ran the same check on each pull request. [[My/AI/Improvement/26/12/28-Ideas-Are-Filed-Under-Their-Subject]] logs that change.
- ## Complication
	- The hook checked for a link, not for the right subject. An agent that files an idea under the wrong subject links that wrong subject too, so the hook passes the misfiled page.
	- It failed pages filed in the right place. On [[2027-01-01 Fri]] it refused my own page `Knowledge/Garden/Idea/Agentic-Knowledge-Garden-Messenger`, which sits under its subject already.
	- I said, on 2027-01-01: "remove the rule, because it doesn't address the problem directly, which is that some things were miscategorized."
	- The link itself was noise. I said, the same day: "linking to the parent namespace is just a way to introduce noise into the backlinks of the namespace," and the rule "goes against my DRY principle and simplicity principle." A page's name already states its parent, so a link to that parent repeats it, per [[My/Principle/Simplify/Don't Repeat Yourself DRY]] and [[My/Principle/Simplify]].
- ## Question
	- Should a commit fail when a new idea page doesn't link its subject?
- ## Answer
	- No. The hook, its script, its test and its CI step are gone. The idea pages filed since 2026-12-28 that linked only their bare parent in `see-also::` lost that link: [[AI/Agent/Idea/27/01/Attention-Bank]], [[GitHub/PR/Idea/27/01/Humanized-Diffs]] and [[Knowledge/Garden/Idea/Path-Hierarchy-of-Addressable-Objects]]. An agent still names an idea for its subject per [[Logseq/Entity/Idea]], which keeps the naming guidance where agents read it before filing.
	- The class of mistake: a check that tests a stand-in for the problem, here a link, rather than the problem itself, here the wrong subject. Such a check passes the mistake it was meant to catch and fails work filed in the right place.
- ## Where it lives
	- [codekiln/logseq-encode-garden#1161 Remove the logseq-idea-subject hook](https://github.com/codekiln/logseq-encode-garden/pull/1161): removes the hook, its script, its test and its CI step.
	- [[Logseq/Entity/Idea]]: the naming guidance, and a Why line with my words.
	- `lefthook.yml` and `.github/workflows/pre-commit-hooks.yml`: the hook and the CI step removed.
- ## How it is checked
	- There is no mechanical check that an idea is filed under the right subject. An agent reads [[Logseq/Entity/Idea]] before filing, and I see misfiled ideas in the journal.
