logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-28 Mon]]
week:: 2026-W53

- ## Situation
	- An AI agent wrote [[ChatGPT/Sites/Report/26/12/Reconcile-Git-Merges-With-Deployed-Sites-and-Artifacts]], a research report on how a merged pull request could publish my app to ChatGPT Sites, a Claude artifact, GitHub Pages and Cloudflare without an agent doing each step.
	- My writing preferences live under [[My/Pref/Writing]] and [[My/AI/Rule/How to Communicate Effectively With Me]]. The `write-for-codekiln` skill in my dotfiles sends every agent to them before it writes, and turns writing I send back into a new preference.
- ## Complication
	- I sent the report back four times on 2026-12-28, each time for something the preferences didn't name clearly enough:
		- "'hand-carrying' ... agents don't have hands (yet). 'running exactly that commit' - unclear what problem we are trying to solve. ambiguous pronouns."
		- "throughout *what* exactly?", on "sitesync is the reference implementation throughout".
		- "super awkward: 'non-person credential' and 'publishes a new version ... from CI' why the focus on CI?"
		- "an agent 'run in their own cloud, on the plan, acting as the owner' is quite weird."
- ## Question
	- What should the preferences say so the next agent doesn't write these faults?
- ## Answer
	- Each class now has my words and a before and after on the preference page that covers it:
		- A page that weighs ways to reach a goal states the goal in my terms first, then says why one way is the first to check, on [[My/Pref/Writing/Win the Reader's Trust/Persuade with Simple Narrative]].
		- A word that points at the rest of the page, such as *throughout*, *above*, *below* or *the case*, names what it means, on [[My/AI/Rule/How to Communicate Effectively With Me/Never make the reader resolve a reference]].
		- A figure of speech for something a program does, such as "hand-carrying", becomes what the program does, on [[My/Pref/Writing/Avoid Distractors such as Awkward or Superfluous Metaphors]].
		- A phrase built to sound exact, such as "non-person credential" or "on the plan, acting as the owner", becomes words I'd use, on [[My/Pref/Writing/Avoid Jargon, Especially Tech-speek]].
	- The class this fixes: writing I send back that the preferences only covered faintly. The fix goes in the preferences every agent reads, not in a rule for report pages, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]].
	- An agent first read the class as "only Decision pages get a fresh reader" and started putting a fresh-reader review back into `write-for-codekiln`. I had removed that review on purpose in [codekiln/dotfiles#1172 one writing skill for all agent writing](https://github.com/codekiln/dotfiles/pull/1172), because I want one writing skill that improves from my corrections, not a filter afterwards. The dotfiles manager stopped that change, [codekiln/dotfiles#1180](https://github.com/codekiln/dotfiles/pull/1180), and it doesn't merge.
- ## Where it lives
	- [codekiln/logseq-encode-garden#1048 rewrite the merge-to-publish report so it reads clearly the first time](https://github.com/codekiln/logseq-encode-garden/pull/1048): rewrites the report and adds the four examples to the preference pages.
- ## How it is checked
	- No mechanical check: whether a page states its goal first or uses a figure of speech takes a reader's judgment. `mise run prose:lint` checks only single words from [[My/AI/Rule/How to Communicate Effectively With Me/Words and Phrases to Avoid]].
