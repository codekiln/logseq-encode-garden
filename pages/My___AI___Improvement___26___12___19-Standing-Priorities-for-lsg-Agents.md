logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- Agents working on `lsg` now read a rule, `.rulesync/rules/priorities.md`, with three standing priorities.
		- The LazyVim Logseq book comes first when an agent chooses work. It moves the book's open pull requests to merge, then writes the next lesson from the plan in [logseq-gardener#1271](https://github.com/codekiln/logseq-gardener/pull/1271) for [logseq-gardener#1199](https://github.com/codekiln/logseq-gardener/issues/1199), after reading every comment I left on the book.
		- Open pull requests are finished before new issues start. A manager runs `gh pr list` and gives each open pull request a worker before starting a new issue. A pull request with no activity for 8 hours counts as stale, and the manager gives it a worker without waiting for me. A session that stops before its pull request merges comments on the pull request with what it still needs, and sends its manager the link.
		- A review question about design or behavior no longer stops a pull request. The worker takes the option it recommends, records the choice and the reason in the pull request's description, and merges once the review has no open comments and CI passes. I give feedback on the released result, and that feedback becomes a new issue. A pull request waits on me only for decisions that are always mine: credentials, production or outward actions in my name, and anything auto mode guards.
- ## Why
	- On [[2026-12-19 Sat]] I wrote: "i asked multiple times for multiple workers on multipel computers to continue merging and continue the tutorial." At 19:14 I added: "it makes me uncomfortable how many unmerged prs there are. can you ensure things don't get stale?" The request lived only in sessions, so no agent carried it to the next one.
	- Later on [[2026-12-19 Sat]] I wrote: "i would prefer to get full drafts, fully merged and released, and then provide feedback on those, rather than hold up the pr process. i want things to move along at a good clip." Pull requests were waiting on my answers to design questions an agent could settle itself.
- ## Where it lives
	- [logseq-gardener#1273 docs(rules): make the LazyVim Logseq book the standing priority](https://github.com/codekiln/logseq-gardener/pull/1273) adds the rule, for [logseq-gardener#1272 Record the LazyVim Logseq book as the standing priority for agents](https://github.com/codekiln/logseq-gardener/issues/1272).
	- The same pull request, [logseq-gardener#1273](https://github.com/codekiln/logseq-gardener/pull/1273), adds the section "Merge without waiting on codekiln" to `.rulesync/rules/priorities.md`, so a worker knows which questions it settles itself.
	- `rulesync generate` copies the rule into each harness's files in logseq-gardener.
- ## How it is checked
	- There is no mechanical check yet. A session that chooses work reads the rule.
