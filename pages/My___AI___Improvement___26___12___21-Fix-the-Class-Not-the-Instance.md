logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- An agent in any harness treats a rule, skill, hook or memory that names a single instance as a warning sign: it names the class of mistake, fixes the class, and keeps the instance as the example. The class: fixes scoped to one case instead of the gap that let it through.
- ## Why
	- On 2026-12-21 at 08:11, after an agent left room for a rule about one vendor's email: "I don't want a rule specific to [that vendor]. That goes deeply against my principles, to have one-off rules. ... My principle is to make general purpose fixes."
- ## Where it lives
	- [[My/AI/Rule/Fix-the-Class-Not-the-Instance]] holds the rule, linked from [[My/Principle/Own-the-System-Around-the-Models]] and [[My/AI/Rule/Suggest-Fixes-That-Reach-Every-Agent]].
	- [[Logseq/Entity/AI/Improvement]] now asks each improvement's `What changed` to name the class it fixes.
	- [codekiln/dotfiles#895](https://github.com/codekiln/dotfiles/pull/895) adds the global rule every harness reads at startup, and the checks in the `log-agent-improvement` and `codekiln-review` skills.
	- [logseq-encode-garden#908 fix the class of mistake, not the instance](https://github.com/codekiln/logseq-encode-garden/pull/908) adds the rule and this page, and [logseq-encode-garden#909 link dotfiles#895 and trim the fix-the-class example](https://github.com/codekiln/logseq-encode-garden/pull/909) links the dotfiles half.
- ## How it is checked
	- The `log-agent-improvement` skill asks whether a fix names a single instance before its page is written, and the `codekiln-review` reviewer comments on any added rule, skill, hook or memory that does. Both are agent checks, not mechanical ones.
