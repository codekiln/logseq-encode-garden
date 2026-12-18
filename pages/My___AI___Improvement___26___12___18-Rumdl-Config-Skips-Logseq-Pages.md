logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- Each of my Logseq gardens carries a [[rumdl]] config that skips its `pages/` and `journals/`, so agents lint Markdown in a garden the same way as anywhere else. The global rule's paragraph telling agents to skip those folders by hand is down to one sentence: never pass `--no-exclude` there.
- ## Why
	- [[Person/codekiln]] at 08:55 ET, after reading a brief that told an agent not to run rumdl on `pages/` or `journals/`: "It seems kind of poorly designed if you have to tell agents not to run rumdl in logseq gardens. Can you find a way to make that so that you don't have to do that every single time?"
	- logseq-encode-garden and [[Person/codekiln/GitHub/logseq-garden]] already had the config. Agents copied the hand rule into every brief anyway.
- ## Where it lives
	- [dotfiles#600 let each garden's config skip Logseq pages, and check it](https://github.com/codekiln/dotfiles/pull/600) cuts the global rule's paragraph to one sentence and adds the check.
	- [dotfiles#601](https://github.com/codekiln/dotfiles/pull/601) syncs and archives its OpenSpec change `rumdl-gardens-skip-by-config`.
	- [logseq#3](https://github.com/codekiln/logseq/pull/3) and [gitpa#204](https://github.com/codekiln/gitpa/pull/204) add the config to the two gardens that lacked it. [gitpa#205](https://github.com/codekiln/gitpa/pull/205) fixes a comment in it.
- ## How it is checked
	- `mise run logseq:check-rumdl-config` in my dotfiles asks rumdl whether it filters out a tracked page in each garden under ghq, and `mise run update` warns when one isn't. With `force-exclude = true`, rumdl 0.4.2 left a page untouched under `check`, `check --fix` and `fmt`.
