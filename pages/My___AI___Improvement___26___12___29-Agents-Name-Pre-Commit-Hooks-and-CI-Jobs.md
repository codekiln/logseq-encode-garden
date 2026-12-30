logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-29 Tue]]
week:: 2026-W53

- ## Situation
	- [[check-pr-ready/Glossary]] defines the names for my standard for a ready pull request: a readiness rule is one `expect` line in check-pr-ready's test file in my dotfiles, a repository requirement is one entry of a repository's `.github/pr-ready.json`, and a readiness edit is a pull request that changes either.
	- Two other things also decide whether a pull request can merge: the pre-commit hooks lefthook runs before each commit, listed in `lefthook.yml`, and the CI jobs GitHub Actions runs on each pull request, from workflow files under `.github/workflows/`. The glossary named neither.
- ## Complication
	- [[lefthook/Decision/Run-Page-Names-and-Identity-Guard-in-CI]] called the `logseq-page-names` and `identity-guard` pre-commit hooks "checks", and called their missing CI jobs "CI checks". `lefthook.yml` and the workflow named "Pre-commit checks" used the same word.
	- codekiln, 2026-12-29: "I thought we were going to call these pr readiness rules, not checks, tests, gates etc?"
	- They are not readiness rules either. With no glossary name for them, an agent reached for "check", "test" or "gate", which name nothing in particular.
- ## Question
	- What does an agent call a pre-commit hook and a CI job, and how does each relate to a readiness rule?
- ## Answer
	- The glossary now defines pre-commit hook and CI job: what each is, where it lives, and how it reaches check-pr-ready. A repository's pre-commit hooks count toward a ready pull request only through the CI jobs that run the same commands, and a failing CI job is a to-do under the readiness rule `a red and a running check are to-dos`. The glossary says "test" and "gate" name none of these, and "check" names only the result GitHub shows for a CI job.
	- The Decision page, the `# CI:` comments in `lefthook.yml`, the `lefthook:check-ci` task's message, and the workflow, renamed to "Pre-commit hooks" in `pre-commit-hooks.yml`, use those names.
	- The class of mistake: calling several distinct things by one generic word when a glossary could name each by what runs it. The fix is a glossary entry every agent meets through check-pr-ready, not a word list for this one page.
- ## Where it lives
	- [codekiln/logseq-encode-garden#1089 · name pre-commit hooks and CI jobs in the glossary](https://github.com/codekiln/logseq-encode-garden/pull/1089): the pull request that carries every change below.
	- [[check-pr-ready/Glossary]]: the new entries Pre-commit hook and CI job, which check-pr-ready's help and to-do list link.
	- [[lefthook/Decision/Run-Page-Names-and-Identity-Guard-in-CI]]: rewritten with those names.
	- `lefthook.yml`, `mise-tasks/lefthook/check-ci` and `.github/workflows/pre-commit-hooks.yml` in this garden: the comments, the message and the workflow name.
- ## How it is checked
	- `mise run prose:lint` flags "gate" in any file an agent writes. No mechanical check yet catches "check" or "test" used for a pre-commit hook or a CI job.
