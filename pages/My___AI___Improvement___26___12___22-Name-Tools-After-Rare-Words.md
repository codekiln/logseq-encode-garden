logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- An agent names a tool, task, skill or page after a plain-English word that is rare across codekiln's repositories, and counts each candidate with `rg -c` before it chooses. `tmux:hand-command` became `tmux:prefill`, and the skill `hand-codekiln-a-command` became `prefill-a-command`. The class: a name made of common words, which a search can't find and a reader can't tell apart from everything else.
- ## Why
	- On 2026-12-22, about the task: "have an agent rename [dotfiles#1016] to dispel ambiguity throughout. 'hand' has many meanings." When an agent proposed `type-command-for-codekiln`: "think about tf idf". "type", "command" and "codekiln" each appear over 13,000 times across codekiln's repositories; "prefill" appears 5 times.
- ## Where it lives
	- [[My/Pref/Naming/Choose-Rare-Words]] states the preference, with the counts; [[My/Pref/Dev/Naming/Development-Asset]] points at it.
	- [codekiln/dotfiles#1016 prefill finds a command that wrapped](https://github.com/codekiln/dotfiles/pull/1016) renames the task, the skill, its spec and tests, removes the old task on apply, and records the counts in its OpenSpec design.
	- [[My/AI/Rule/Hand-Me-One-Command-to-Run]] names the new task and skill.
- ## How it is checked
	- No mechanical check chooses names. The counts sit in the design and the pull request, so a reviewer can rerun them.
