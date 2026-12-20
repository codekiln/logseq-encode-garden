logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- Agents write a changelog entry for the person who upgrades the tool, in the style of Claude Code's changelog, instead of reusing the pull request title. In `lsg` each pull request description carries a `## Changelog` section that a check requires and the release workflow copies into `CHANGELOG.md` and the GitHub release notes.
- ## Why
	- codekiln, 2026-12-19, on the v0.0.146 release commit: "the changelog entry here looks pretty bare. I want to express a lasting preference that changelogs look a bit like the changelogs that anthropic leaves for claude code."
	- Each entry had been the squash commit's subject, which tells a reader neither what changed for them nor how to use it.
- ## Where it lives
	- [[My/Pref/Dev/Tool/SCM/Changelog/Write-for-Readers]]: the preference, for every repository.
	- [PR #1282 · feat(release): write changelog entries for readers from pull request descriptions](https://github.com/codekiln/logseq-gardener/pull/1282): the `lsg` check, the release step, the pull request template, and the rule `.rulesync/rules/changelog.md` that every harness reads.
	- [Issue #1280 · Write changelog entries for readers, like Claude Code's changelog](https://github.com/codekiln/logseq-gardener/issues/1280): codekiln's request.
- ## How it is checked
	- In `lsg`, the required `title` check runs `mise run pr:changelog`, which fails a `feat`, `fix`, `perf`, `revert` or breaking pull request without the section, and fails a bullet that doesn't start with an allowed verb. Unit tests in `scripts/release/test_changelog.py` cover the check and the release rewrite. Other repositories have no mechanical check yet.
