logseq-entity:: [[Logseq/Entity/Software/Plugin]]
created-by:: [[Person/Oli Morris]]

- # [CodeCompanion](https://github.com/olimorris/codecompanion.nvim)
	- A chat buffer and inline editing for [[nvim]], over model APIs or over the [Agent Client Protocol](https://agentclientprotocol.com), which lets it drive agents such as [[Claude Code]], [[Codex]] and [[GitHub/CoPilot/CLI]] as child processes.
	- An agent's file edits come up as a diff to approve or reject.
	- Claude Code runs through the `claude-agent-acp` adapter and signs in with a token from `claude setup-token`, which uses a Claude subscription, or with an API key. Codex runs through `codex-acp` and signs in with ChatGPT when the adapter sets `auth_method = "chat-gpt"`. The [ACP adapter docs](https://codecompanion.olimorris.dev/configuration/adapters-acp) cover both.
	- It also talks to [[GitHub/CoPilot]] as a model provider.
	- [[LazyVim]] has no extra for it.
