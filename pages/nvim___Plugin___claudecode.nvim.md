logseq-entity:: [[Logseq/Entity/Software/Plugin]]
created-by:: [[Co/Coder]]

- # [claudecode.nvim](https://github.com/coder/claudecode.nvim)
	- Connects [[nvim]] to the [[Claude Code]] CLI over the same local WebSocket protocol the [[VSCode]] and JetBrains extensions use. Claude sees the current selection, opens files, and shows each proposed edit as a Neovim diff: `:w` accepts it and `:q` rejects it.
	- Runs your installed `claude`, so it signs in with your own Claude subscription or API key.
	- [[LazyVim]] ships it as the `ai.claudecode` extra, with keys under `<leader>a`: `<leader>ac` toggles Claude, `<leader>as` sends the selection, `<leader>aa` and `<leader>ad` accept and reject a diff.
	- Claude runs in a Neovim terminal by default. With `terminal = { provider = "none" }`, start `claude --ide` in another [[tmux]] pane and the diffs still open in Neovim.
