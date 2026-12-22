logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- An agent drafts or proposes a bug report, issue or pull request to a project I don't own only when I keep a fork of it to work around the problem. Otherwise it records the finding where the workaround lives and brings me no decision. The class: an outward action in my name whose cost to me, validating and wording it, outweighs the pain the bug causes me.
- ## Why
	- [[2026-12-22 Tue]], on [[mise/upgrade/Decision/Report-That-Upgrade-Skips-Lockfile-Checksums]]: "no. don't file. this is a waste of my time. [...] in general, i'm not going to submit bug reports to open source projects unless i'm already feeling enough pain because i've forked their repo to get around something."
	- The agent had already worked around the mise bug in my dotfiles, so the report would only have helped upstream, at the cost of my time.
- ## Where it lives
	- [[My/AI/Rule/Report-Upstream-Only-From-a-Fork]] is the rule every harness reads at session start; [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]] points at it under outward actions.
	- [codekiln/dotfiles#1007 bring an upstream report only when codekiln keeps a fork](https://github.com/codekiln/dotfiles/pull/1007), for [codekiln/dotfiles#1005](https://github.com/codekiln/dotfiles/issues/1005): the `bring-codekiln-a-decision` skill links the rule, and the two drafts in `docs/upstream/` are marked not filed.
- ## How it is checked
	- No mechanical check yet. The `protect-codekiln-attention` spec in the dotfiles records the behavior, and `rulesync-skill-generation` checks the skill reaches every harness.
