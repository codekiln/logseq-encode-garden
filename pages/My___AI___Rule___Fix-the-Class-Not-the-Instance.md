see-also:: [[My/Principle/Own-the-System-Around-the-Models]], [[My/AI/Rule/Suggest-Fixes-That-Reach-Every-Agent]], [[My/Principle/Problem/Solving/4 - Work Towards Fundamental Change]], [[Logseq/Entity/AI/Improvement]]

- I make general-purpose fixes. A rule, skill, hook or memory that names a single instance, such as one vendor, one file, one person, one tool or one prompt wording, is almost always a sign the agent has gone against my principles. Before writing one, the agent names the class of mistake the instance belongs to, fixes that class, and names the instance only as the example in the rule's why.
- # What the agent does
	- Ask which judgment, step or check let the instance through, and what other instances the same gap would let through. That gap is the class.
	- Find the rule, skill or check that already covers the class and extend it. Write a new rule only when none fits.
	- Write the fix so it would have caught the instance without naming it, then try it on a second instance it was never told about.
	- Name the instance once, in the rule's example, as the evidence the rule came from.
- # Where an instance belongs
	- An instance can live as data that a general rule reads, such as an entry in a list of senders or a tool's own config, never as a rule of its own.
- # How it is checked
	- The `log-agent-improvement` skill in my dotfiles asks, before a page is written: does this rule, skill, hook or memory name a single instance? The page's `What changed` names the class it fixes, per [[Logseq/Entity/AI/Improvement]].
	- The `codekiln-review` reviewer asks the same of every rule, skill, hook or memory a pull request adds, and comments with the class when one names an instance.
- # What it costs me
	- Nothing now beyond reading this page. Later, each fix reaches me already general, so the same class of mistake doesn't come back as a new instance for me to correct. The review comments go to the writer agent, not to me.
- # Why
	- [[2026-12-21 Mon]], 08:11: an inbox check ranked a security email from a vendor I've never used at the top of my list. I asked not to be asked about that vendor again, and the agent that took the request left room for a rule about that one vendor's email. The class was a triage step that ranked mail from a sender I have no relationship with as if it mattered. I said:
		- > That's silly. You were gonna make a rule specific to [that vendor]? I don't want a rule specific to [that vendor]. That goes deeply against my principles, to have one-off rules. In fact, if that's not clear, then in the spirit of AI sovereignty and hill climbing, I need you to make a process improvement to make sure that one-off fixes are almost always a sign of an agent doing something that goes against my principles. My principle is to make general purpose fixes.
