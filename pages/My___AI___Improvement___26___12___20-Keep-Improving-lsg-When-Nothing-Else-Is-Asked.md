logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- When I have asked for nothing else, a manager working on `lsg` keeps two or three workers going and picks the next best work whenever one finishes.
		- It picks in this order: the LazyVim Logseq book and the open pull requests; then these large issues: [logseq-gardener#1306 Epic: grow lsg into a live LazyVim and web editor](https://github.com/codekiln/logseq-gardener/issues/1306), [logseq-gardener#1301 Add a rule for turning a Logseq feature into idiomatic LazyVim](https://github.com/codekiln/logseq-gardener/issues/1301) and [logseq-gardener#955 Audit what Logseq Desktop can do that Neovim with lsg can't](https://github.com/codekiln/logseq-gardener/issues/955); then the rest of the open issues.
		- The manager skips any issue another session has claimed, and the worker claims its issue with `mise run work:claim` before it starts, as `lsg`'s `work-claims.md` rule says, so each computer works on its own issues.
		- When a message says the manager's session has sat idle, the manager picks the next item, the same as when a worker finishes.
- ## Why
	- On [[2026-12-20 Sun]] I said: "make sure that this computer is regularly working on logseq gardener stuff, trying to improve it periodically. I don't want to specify exactly what, but you know, like, it should try to pick the next best thing, and it should keep sequencing it." Until now a manager waited for me to name the next job.
- ## Where it lives
	- [logseq-gardener#1314 docs(rules): keep improving lsg when nothing else is asked](https://github.com/codekiln/logseq-gardener/pull/1314) adds the section "Keep improving lsg when nothing else is asked" to `.rulesync/rules/priorities.md`, for [logseq-gardener#1309 Keep improving lsg continuously by default](https://github.com/codekiln/logseq-gardener/issues/1309).
	- `rulesync generate` copies the rule into each harness's files in logseq-gardener.
- ## How it is checked
	- There is no mechanical check yet. A manager that chooses work reads the rule.
