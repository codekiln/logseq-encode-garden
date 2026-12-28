logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-28 Mon]]
week:: 2026-W52

- ## Situation
	- The dotfiles check `mise run prose:lint` builds a Vale style from [[My/AI/Rule/How to Communicate Effectively With Me/Words and Phrases to Avoid]]. A PostToolUse hook shows its findings to an agent that just wrote Markdown, and a pre-commit run reports them. A finding at warning level asks an agent to avoid a word; only a rule promoted to error blocks a commit.
- ## Complication
	- The page says not to use "gate" as a metaphor, yet agents kept writing "the gate fails" and "local gate" all through 2026-12-28. The rule matched only the bare word, so "gates", "gated" and "gating" passed; the `Block` heading, written in backticks, never matched anything; and an alert never said what to write.
	- codekiln, 2026-12-28, in the dot-manager pane: "I don't want to 'ban' it I want agents to avoid it."
- ## Question
	- How can every entry on the page reach the check as a warning, so an agent is told what to write instead without any word becoming a ban?
- ## Answer
	- A word on the page now matches its inflections, backticks around a heading no longer hide it, and a `Say instead:` bullet under an entry is appended to the alert. "gate" tells the writer to name what actually runs, such as "the pre-commit hooks" or "CI's checks". Rules promoted to error stay exact-word bans, and "gate" is not promoted.
	- The class of mistake: a rule that matches one spelling of a word, or none, so the agent swaps the form and keeps the habit. "gate" is the example, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]].
- ## Where it lives
	- [codekiln/dotfiles#1158](https://github.com/codekiln/dotfiles/pull/1158), "fix(prose): words-to-avoid matches inflections and says what to write": the generator, its tests and the OpenSpec change.
	- The `Say instead:` bullet under the "gate" entry on [[My/AI/Rule/How to Communicate Effectively With Me/Words and Phrases to Avoid]], in this pull request.
- ## How it is checked
	- `test/prose-lint-page-coverage.py` in the dotfiles runs the real Vale against a fixture page, and the `prose-lint-style-isolation` pre-commit hook runs it whenever the task or the test changes.
