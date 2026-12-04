logseq-entity:: [[Logseq/Entity/Software/Plugin]]
created-by:: [[Person/Folke Lemaitre]]

- # [sidekick.nvim](https://github.com/folke/sidekick.nvim)
	- Runs AI CLIs such as [[Claude Code]], [[Codex]], [[GitHub/CoPilot/CLI]], the Cursor CLI (`cursor-agent`) and Gemini CLI beside [[nvim]], and sends them the file, the selection, the function under the cursor or the diagnostics as text in the prompt. Neovim reloads the files a CLI changes.
	- Each CLI signs in on its own: `claude` with your Claude login, `codex` with `codex login` and your ChatGPT account. The CLI asks for approval of edits in its own terminal; the plugin shows no diffs.
	- Adds next edit suggestions from `copilot-language-server`, the official [[GitHub/CoPilot]] language server, which needs a Copilot subscription and [[nvim]] 0.11.2 or newer. Sign in with `:LspCopilotSignIn`. [[LazyVim]]'s extra puts them on `<tab>`.
	- With `cli.mux.enabled = true`, each CLI runs in its own [[tmux]] session that survives a Neovim restart, shown in a Neovim terminal, a tmux split or a tmux window (`create = "terminal"`, `"split"` or `"window"`).
	- [[LazyVim]] ships it as the `ai.sidekick` extra. Its `<leader>aa`, `<leader>as` and `<leader>ad` keys are the same ones the `ai.claudecode` extra uses.
