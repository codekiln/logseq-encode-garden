logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- When I ask a draft to "quote" the person a reply answers, the agent puts their message in a block quote and writes the reply under it, with no inline quotes of their words. A draft also writes to its reader as a peer in their own field, and is explicit by naming the exact file, line or copy of a thing.
- ## Why
	- [[Person/codekiln]], relayed at 14:14 ET: a draft wove a colleague's words into its sentences as inline quotes, which read as quoting them to catch a mistake. The same draft explained package dependencies to a DevOps engineer through an `apt-get` analogy, and I said "it's like you're trying to make [them] mad at me." I had asked for "specific and explicit", and the draft named only the file a token lived in.
	- The `draft-message-for-codekiln` skill and the drafts rule said nothing about quoting the person answered or about the reader's expertise.
- ## Where it lives
	- [[My/AI/Rule/Draft-for-Others-in-a-Markdown-File]] gained a "Quoting and register" section in [logseq-encode-garden#765 drafts block-quote the person answered and write to them as a peer](https://github.com/codekiln/logseq-encode-garden/pull/765), which also points [[My/AI/Rule/How to Communicate Effectively With Me/A block quote in a draft means I am quoting someone else]] at it.
	- [dotfiles#660 block-quote the person answered, and write to them as a peer](https://github.com/codekiln/dotfiles/pull/660) adds the same guidance to the `draft-message-for-codekiln` skill, for [dotfiles#658](https://github.com/codekiln/dotfiles/issues/658).
	- [dotfiles#661](https://github.com/codekiln/dotfiles/pull/661) syncs and archives its OpenSpec change `draft-quotes-as-block-quotes`.
- ## How it is checked
	- There is no mechanical check: a hook can't tell whether I asked for a quote or what the reader knows.
	- A scripted `claude -p` run with the new skill text, drafting a Slack reply that quotes a DevOps engineer about a token, passed: his message sat in a block quote with the reply under it, no inline quotes, the exact secret name and line, and no explanation of dependencies. Codex and Copilot CLI receive the skill but were not run.
