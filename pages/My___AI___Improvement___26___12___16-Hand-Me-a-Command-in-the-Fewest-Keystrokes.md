logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-16 Wed]]
week:: 2026-W51

- ## What changed
	- An agent hands me a command by the hand-off with the fewest hoops: it runs it itself when Touch ID or a permission prompt is my yes, or types it into a pane with `mise run tmux:hand-command`, and never leaves a command for me to copy out of a paragraph. The class: hand-offs that make me retype, copy or relay what an agent could run or stage.
- ## Why
	- On 2026-12-16: "figure out how to improve the system so the agents that have commands for me to enter minimize the number of keystrokes it takes for me to take their advice." A worker had printed a 1Password login command inside a paragraph, wrapped across two lines, and asked for a go by message.
- ## Where it lives
	- [logseq-encode-garden#714 hand codekiln a command in the fewest keystrokes](https://github.com/codekiln/logseq-encode-garden/pull/714) rewrites [[My/AI/Rule/Hand-Me-One-Command-to-Run]] around hoops and changes [[My/AI/Rule/Tell me before you ask 1Password for a secret]].
	- [dotfiles#552 hand codekiln a command in the fewest keystrokes](https://github.com/codekiln/dotfiles/pull/552) adds the global rule and the `tmux:hand-command` task.
- ## How it is checked
	- The dotfiles pull request above ran scripted scenarios before and after, in `openspec/changes/fewest-keystrokes-to-act/evals/`. Nothing runs them on each change.
