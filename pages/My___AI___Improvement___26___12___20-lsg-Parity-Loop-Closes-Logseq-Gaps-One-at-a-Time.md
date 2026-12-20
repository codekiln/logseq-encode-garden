logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- When I have asked for nothing else, a manager on `lsg` gives a worker the next gap between Logseq Desktop and LazyVim: the first Partly or Not yet row of the audit at `lsg/Ref/Logseq-Desktop-in-Neovim`. The worker builds it the LazyVim way, tries it in a worktree of a real garden, and updates the audit row and the place a reader learns the feature in the same pull request.
	- `mise run docs:check` fails when an audit row has no status or no link to where it's learned, or when a key the Neovim plugin adds appears in no row.
- ## Why
	- [[2026-12-20 Sun]]: "I want there to be a regular process that converges on feature parity between logseq desktop and LazyVim with the LSG NeoVim plugin installed, without me having to specify every last little thing."
	- I also wanted every feature that works, and every one that's planned, to appear in the user guide in the right section.
- ## Where it lives
	- [logseq-gardener#1359 Add the Logseq-to-LazyVim parity loop to the standing priorities](https://github.com/codekiln/logseq-gardener/pull/1359) adds the loop to the project's `priorities.md` rule, which every harness reads.
	- [logseq-gardener#1358 Check that the Logseq Desktop audit maps every feature and key](https://github.com/codekiln/logseq-gardener/pull/1358) adds the check, and [logseq-gardener#1357 Link each Logseq Desktop feature to where you learn it](https://github.com/codekiln/logseq-gardener/pull/1357) adds the Learn it column it reads. All three serve [logseq-gardener#1356](https://github.com/codekiln/logseq-gardener/issues/1356).
- ## How it is checked
	- `mise run docs:check`, run in CI, enforces the audit's rows. No mechanical check yet shows that a manager runs the loop; [[My/AI/Improvement/26/12/20-Keep-Improving-lsg-When-Nothing-Else-Is-Asked]] covers the manager picking work at all.
