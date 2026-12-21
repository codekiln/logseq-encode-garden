logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Person/shortdiv]]

- # [shortdiv/parseltongue](https://github.com/shortdiv/parseltongue)
	- 1 [[GitHub/Star]] as of 2026-12-21. On npm as [@shortdiv/parseltongue](https://www.npmjs.com/package/@shortdiv/parseltongue), version 0.1.0 published 2026-11-13.
	- A library that parses coding-agent session logs into one list of events, so viewers and analytics tools don't each write their own parsers.
		- Reads [[Claude/Code]], [[Codex]] and pi JSONL logs, and rows you read yourself from the SQLite databases of opencode, [[CursorAI]] and [[Zed]]. Gemini CLI and Qwen Code are recognised but not read yet.
		- Events are text-free by default: a prompt, reply, tool call or token count carries no text unless you ask for it, and never carries tool arguments or results.
		- Browser-safe, with no runtime dependencies and no file or database access of its own.
	- Written in TypeScript. MIT.
	- It does for [[AI/Coding/Session]] histories what [[rulesync]] does for rules: one format over many harnesses. [[Person/Timothy-Dillan/GitHub/harness-recall]] does the same as a CLI with search and export.
	- ## Announcement
		- [Divya's LinkedIn post](https://lnkd.in/p/edDknS_e), about 2026-11, linking [the package](https://lnkd.in/g3-Ndikh):
			- > Every agent saves session data a little differently. … each time, I've found myself writing and rewriting custom parsers to normalize session data across coding agents.
		- [[Person/shortdiv/GitHub/parseltongue/Asset/Screenshot/LinkedIn-Announcement/png]]
