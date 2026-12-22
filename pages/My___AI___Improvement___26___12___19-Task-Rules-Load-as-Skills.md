logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- My global startup rule, which every session in every harness reads in full, drops from 2,119 to 1,076 words. The sections that only one kind of task needs now load as skills when that task comes up. They cover handing me a command, building a Decision page, committing a rewritten `mise.lock`, messaging another agent session, linting Markdown, and the garden change flow.
	- The startup rule keeps the parts that must stop an agent before any skill would load: which calls are mine, never asking in chat or a picker, and never typing into a pane with `tmux send-keys`.
- ## Why
	- [[My Note]] [[2026-12-18 Fri]], on pruning in [[My/AI/Continual-Learning-Policy]]: "if we don't have an eval to catch a regression, then we need to be more careful. in general, i think we need to move more out of global context into skills."
	- On the 156-word `mise.lock` section: "lol that takes 150+ words?"
- ## Where it lives
	- [dotfiles#744 Move task-specific startup instructions into skills](https://github.com/codekiln/dotfiles/pull/744) adds the six skills, trims `overview.md`, and archives the OpenSpec change `move-startup-rules-into-skills`, for [dotfiles#709 Move task-specific startup instructions into skills](https://github.com/codekiln/dotfiles/issues/709).
	- The garden rule pages the skills link, such as [[My/AI/Rule/Hand-Me-One-Command-to-Run]] and [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]], are unchanged.
	- [[2026-12-20 Sun]]: this garden's own always-loaded rules, `logseq-core` and `overview`, drop from 1,604 to 622 words. The overview's skills index goes, since skills load by their descriptions; the LFM nesting example and the unique-file-name rule move into the `logseq-lfm` skill.
	- [logseq-encode-garden#862 Trim the garden's always-loaded rules](https://github.com/codekiln/logseq-encode-garden/pull/862) is the garden half, recovered after its worker was killed.
- ## How it is checked
	- `test/startup-skills-generation.sh` in the dotfiles fails when a skill misses a harness, when its description loses the words a request would use, or when a generated startup file holds a section a skill took over.
	- `evals/skill-found-for-task` gives an agent each task with only the trimmed startup rule and the one skill, and passes when the agent loads the skill and follows it. All five cases passed on [[Claude Code]] on [[2026-12-19 Sat]].
