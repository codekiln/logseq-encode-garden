logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Person/Mario Zechner]]

- # [Pi](https://pi.dev)
	- A minimal, self-modifying AI coding agent. Stripped of most built-in features, such as plan mode; users extend it themselves by writing hook-based extensions the agent loads into its own process.
	- That mechanism is [[PiAI/Extension]].
	- Connects to MCP servers over stdio or streamable HTTP, as of December 2026 ([Pi MCP servers](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/mcp.md)).
	- Other programs drive it with `pi --mode rpc`, JSONL commands and events over stdin and stdout, or in process with its SDK ([Pi RPC mode](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/rpc.md)).
	- [[OpenClaw]] started as a fork of Pi (originally called Tau) and later adopted Pi directly as its underlying agent core.
	- Written in [[TypeScript]].
	- Developed under [[Earendil]] (Earendil Works), the company founded by [[Person/Armin Ronacher]].
