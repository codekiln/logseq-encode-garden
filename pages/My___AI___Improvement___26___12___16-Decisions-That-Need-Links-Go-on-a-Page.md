logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-16 Wed]]
week:: 2026-W51

- ## What changed
	- A decision that needs links opens on a page beside the agent with `tmux:show-page`, and I answer in a word; the picker stays only for a short question with one-line options. The class: decisions put where their links can't be opened. [[My/AI/Improvement/26/12/18-Decisions-on-a-Decision-Page]] took the next step and dropped the picker.
- ## Why
	- On 2026-12-16, after a picker offered options whose links I couldn't open; the rule page keeps my two quotes from that day.
- ## Where it lives
	- [logseq-encode-garden#715 put a decision that needs links on a page, not in a picker](https://github.com/codekiln/logseq-encode-garden/pull/715) changes [[My/AI/Rule/Hand-Me-One-Command-to-Run]] and [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]].
	- [dotfiles#556 put a decision that needs links on a page, not in a picker](https://github.com/codekiln/dotfiles/pull/556) carries it to the global rule and `tmux:show-page`.
- ## How it is checked
	- The dotfiles pull request above ran scripted scenarios in `openspec/changes/decisions-on-a-page/evals/`. Nothing runs them on each change.
