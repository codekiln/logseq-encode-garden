logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- The global rule states the pointer rule's three parts, and a Stop hook runs `check-bare-references` on each reply and sends back one with a bare reference such as `#545`, `PR #568` or a lone short SHA. The class: references I have to look up by hand.
- ## Why
	- [dotfiles#572 agents write bare issue, PR and commit references](https://github.com/codekiln/dotfiles/issues/572), filed 2026-12-18: agents kept writing bare references in replies, which a terminal shows as plain text.
- ## Where it lives
	- [dotfiles#574 point every agent at the pointer rule and check replies for bare references with a Stop hook](https://github.com/codekiln/dotfiles/pull/574) adds the rule sentence, the hook and the script, through the OpenSpec change `check-bare-references`.
	- [[My/AI/Rule/How to Communicate Effectively With Me/A pointer carries a link, an id with a slug, and a reason]] is the rule. [[My/AI/Improvement/26/12/19-Links-Titled-With-Only-an-Id-Are-Flagged]] extended the hook.
- ## How it is checked
	- The hook itself is the check on each reply, and `test/check-bare-references.sh` in the dotfiles tests it.
