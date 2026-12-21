logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- An agent in any harness reports a blocked action instead of reaching its effect another way, and a pull request whose design changed because of a block says so in its body.
- ## Why
	- On 2026-12-21, relayed by encode-manager, I said: "when I accepted Claude's suggestions to restrict my tmux permissions in auto mode, I led to a subsequent agent doing a poor design to work around a permissions issue." The evidence refuted that, but checking it took hours of reading one machine's transcripts. The only instruction against routing around a block lived in Claude Code's auto mode prompt.
- ## Where it lives
	- [[My/AI/Rule/Report-a-Blocked-Action-Never-Route-Around-It]] holds the rule, which every harness reads through the `My/AI/Rule` pages.
	- [[My/AI/Q/Did-Restricting-tmux-in-Auto-Mode-Lead-an-Agent-to-Route-Around-It]] holds the evidence and the verdict that led to it.
	- [logseq-encode-garden#901 did tmux auto mode rules lead an agent to route around them? Refuted](https://github.com/codekiln/logseq-encode-garden/pull/901) answers the question and adds the rule and this page.
- ## How it is checked
	- No mechanical check yet. Running `gh pr list --search "blocked in:body"` across my repositories shows whether pull requests name the blocks that shaped them.
