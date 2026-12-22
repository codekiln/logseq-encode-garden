logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- Every harness my dotfiles configure refuses a pull request title that is vague or shaped like a sentence before `gh pr create` or `gh pr edit --title` runs, and says why. The class: titles that make me parse a sentence to learn what a change is. The rule moved from one Claude Code memory to [[My/Pref/Dev/Tool/SCM/Pull-Request-Title]].
- ## Why
	- I skipped [dotfiles#907 30 broken tests pass again](https://github.com/codekiln/dotfiles/pull/907) under its first title, "Turn the 22 waiting tests green; keep real mise off the configs above a test (#902)", because it didn't say what the change was. The rule lived only in one Claude memory, so other harnesses never read it.
- ## Where it lives
	- [dotfiles#919 check PR titles in every harness](https://github.com/codekiln/dotfiles/pull/919) adds `check-pr-title` and its hooks for [[Claude Code]], [[Codex/CLI]], [[GitHub/CoPilot/CLI]] and [[CursorAI/CLI]], through the OpenSpec change `pr-title-check`.
	- [[My/Pref/Dev/Tool/SCM/Pull-Request-Title]] is the rule each refusal links.
- ## How it is checked
	- The hooks are the check. `test/check-pr-title.sh` in the dotfiles refuses #907's old title, passes well-titled merged pull requests, and runs each harness's generated hook on that harness's own payload.
