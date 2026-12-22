logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-16 Wed]]
week:: 2026-W51

- ## What changed
	- A managing agent decides tool choices and inherited settings itself, records the reason where the setting lives and tells me in one line; a call that is mine arrives with its reason and trade-offs, and nothing I must look up. The class: an agent passing its own decisions, and the context-gathering for mine, to my attention.
- ## Why
	- On 2026-12-16, about agents protecting my time the way an executive assistant protects an executive's: "how can we make sure that my agents understand this?" Agents had broken the new garden rules twice that day, and the global instructions said nothing about it.
- ## Where it lives
	- [logseq-encode-garden#712 record codekiln's preferences on protecting their attention](https://github.com/codekiln/logseq-encode-garden/pull/712) adds [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]] and [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]].
	- [dotfiles#549 agents decide calls below codekiln's level and bring the rest with zero hoops](https://github.com/codekiln/dotfiles/pull/549) adds the section of the global rule every harness reads, through the OpenSpec change `protect-attention-global-rule`.
- ## How it is checked
	- The dotfiles pull request above ran each scenario five times in a fresh `claude -p`, graded by a second model; `openspec/changes/protect-attention-global-rule/evals/` holds the scripts and replies. It is a scripted agent run, not a check that runs on each change.
