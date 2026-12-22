logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- A worker that must build and try its change follows the repository's paved commands, which stay inside its worktree. When it is unsure or blocked, it runs the repository's diagnostic for its options, warnings and earlier agents' lessons, and adds a lesson when a try surprises it. The class: a worker that has no single obvious way to do a step invents one, and an invented way can hit a guard that only a person can answer, at night, when no person is there.
- ## Why
	- An lsg worker copied its build out of its worktree to try it in LazyVim, hit a permission prompt, and waited about five hours overnight. On 2026-12-22, in the request that started the fix: "I don't want to put in a detection of auto mode and try to figure out if they're in auto mode, if they're doing the wrong thing. Instead, I want to provide a paved path to the right thing, and then provide diagnostic tools for lower level workers to figure out what their options are, what the guidance is, what the warnings are, and to learn from the experience of prior agents."
	- The fix follows [[My/Principle/Own-the-System-Around-the-Models]]: it lives in versioned files that any model, harness or machine reads, not in one agent's brief or memory.
- ## Where it lives
	- [codekiln/dotfiles#986](https://github.com/codekiln/dotfiles/pull/986) adds the general skill `build-and-try-in-worktree`, which finds a repository's `.paved/build-and-try/` layer, runs its diagnostic and follows its commands.
	- [codekiln/logseq-gardener#1505 add a paved way to build and try lsg, with a diagnostic and lessons](https://github.com/codekiln/logseq-gardener/pull/1505) is the first repository to use the skill: `mise run nvim:try`, `mise run try:doctor`, and `.paved/build-and-try/` with its commands, guards and lessons. Its OpenSpec design holds the five-whys analysis of the incident.
- ## How it is checked
	- `mise run try:doctor` exits 1 when the lsg build is missing or older than the source, and the OpenSpec scenarios in logseq-gardener's `project-workflow` spec describe `nvim:try` and the doctor. Nothing checks mechanically that a worker uses the paved path; the agent instructions every harness loads point at it.
