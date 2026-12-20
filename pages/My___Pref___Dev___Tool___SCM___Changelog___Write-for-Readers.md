see-also:: [[My/Pref/Dev/Tool/SCM]], [[My/Principle/Favor Readers Over Writers]], [[My/Pref/Writing/Use Plain language]]

- A changelog is written for the person who upgrades the tool, not for the person who reviewed the change. Each entry says what the reader can now do, or what no longer goes wrong, and names the key, command or setting.
- [[My Note]] [[2026-12-19 Sat]], on an `lsg` release commit: "the changelog entry here looks pretty bare. I want to express a lasting preference that changelogs look a bit like the changelogs that anthropic leaves for claude code."
- ## What an entry looks like
	- The model is [Claude Code's changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md): one flat list per release, each bullet starting with a verb such as Added, Improved, Changed, Removed or Fixed.
	- A fix describes the problem the reader had: "Fixed `.` after `o` on a block with properties: the repeated block now opens after the properties, as `o` does".
	- Leave out the commit type, the scope and emoji. `*(nvim)* make . repeat the o that opens a block after its properties (#1262)` is a pull request title, not an entry.
	- A release that changes nothing a reader would notice says so in one line.
- ## Nobody has to remember to write it
	- The author writes the entry in the pull request, where a check can require it and the reviewer reads it beside the code, and the release tooling copies it into the changelog and the release notes.
	- In `lsg` that is a `## Changelog` section in each pull request description, checked by the required `title` check and copied by the Prepare release workflow. See [Issue #1280 · Write changelog entries for readers, like Claude Code's changelog](https://github.com/codekiln/logseq-gardener/issues/1280) and [PR #1282 · feat(release): write changelog entries for readers from pull request descriptions](https://github.com/codekiln/logseq-gardener/pull/1282).
