logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- Every skill that merges a pull request runs `find-unlogged.sh --pr <url>` first and holds the merge until the change's log page is open or its body says `AI Improvement: none, <reason>`. The weekly check counts a pull request that adds its own log page or opts out, and `tend-dotfiles` hands what it still finds to a worker to log. The class: a merge path whose checklist leaves out the log step.
- ## Why
	- Improvements merged without pages, and the weekly check listed pages that landed in the same pull request, so `improvement-log-catchup` had to backfill them in [logseq-encode-garden#910](https://github.com/codekiln/logseq-encode-garden/pull/910). Only [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]] asked for the page; the skills workers follow at merge time never did.
- ## Where it lives
	- [codekiln/dotfiles#901 every merge path checks the improvement log first](https://github.com/codekiln/dotfiles/pull/901) changes `find-unlogged.sh`, the merge skills and `tend-dotfiles`, for [codekiln/dotfiles#898](https://github.com/codekiln/dotfiles/issues/898).
	- [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]] step 4 carries the same check, in the pull request that adds this page.
- ## How it is checked
	- `test/merge-skills-log-step.sh` in the dotfiles fails a commit that adds a merge skill without the step, and `test/log-agent-improvement.sh` runs `find-unlogged.sh` against stub `gh` fixtures; both run from the pre-commit hook.
