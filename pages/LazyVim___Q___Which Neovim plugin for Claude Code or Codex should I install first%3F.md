logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/Which Neovim plugins let me use Claude Code or Codex the way the VS Code extensions do?]]

- # Which [[nvim]] plugin for [[Claude Code]] or [[Codex]] should I install first?
	- ## [[AI Answer]]
		- **Short answer:** install one plugin, [[nvim/Plugin/sidekick.nvim]], through the `ai.sidekick` [[LazyVim]] extra. It runs all four AI CLIs on this Mac: `claude`, `codex`, `copilot` and `cursor-agent`. It also adds [[GitHub/CoPilot]] next edit suggestions in the editor. What it gives up is a diff to accept for each edit, which [[nvim/Plugin/claudecode.nvim]] and [[nvim/Plugin/codecompanion.nvim]] offer.
		- The candidates come from [[LazyVim/Q/Which Neovim plugins let me use Claude Code or Codex the way the VS Code extensions do?]]. Facts about sidekick.nvim below were read from its source at [3d80a47e](https://github.com/folke/sidekick.nvim/commit/3d80a47e6375f6d647c9695d3afea6fa1b3275df), the head of `main` on 2026-12-04.
		- ## What sidekick.nvim covers
			- **The four CLIs.** sidekick.nvim ships a definition for each tool it knows under `sk/cli/`. `claude.lua`, `codex.lua` and `copilot.lua` run `claude`, `codex` and `copilot --banner`. `cursor.lua` runs `cursor-agent`, the Cursor CLI. Each CLI signs in on its own, so the logins already on this Mac carry over.
			- **Copilot next edit suggestions.** These come from Copilot's official language server, `copilot-language-server`, which needs [[nvim]] 0.11.2 or newer (this Mac has 0.12.6). The `ai.sidekick` extra turns on the `copilot` server in nvim-lspconfig, and Mason can install the binary. If Neovim asks, sign in with `:LspCopilotSignIn`. The extra puts the suggestions on `<tab>`.
			- **tmux.** With `cli.mux.enabled = true`, each CLI runs in its own [[tmux]] session that survives a Neovim restart, shown as a tmux split or window.
		- ## Why one plugin, and why this one
			- **One plugin covers all four engines and Copilot suggestions.** [[My/Principle/Simplify/Fewer and Deeper]] asks for one credible tool in place of several. Neither of the other plugins covers all four: claudecode.nvim runs Claude Code only, and CodeCompanion would need an adapter installed and configured for each agent.
			- **It is a LazyVim extra by LazyVim's author, [[Person/Folke Lemaitre]].** Turning it on uses LazyVim's own keys and settings. [[My/Principle/Simplify/Prefer Standards and Defaults]] asks for sensible defaults and configuration only where it must exist.
			- **The CLIs stay the interface.** `claude`, `codex`, `copilot` and `cursor-agent` run as they do in a terminal, with their own sign-in, skills and settings. [[My/Principle/CLI/Centricity]] asks for this. Using one way to reach each engine is what [[My/Principle/Simplify/Avoid Cognitive Load]] asks.
			- **It fits tmux.** Its tmux backend gives each CLI its own session, in line with [[My/AI/Rule/Dev/Workflow/Git Worktree PR/Tmux]].
		- ## What sidekick.nvim gives up
			- **A diff to accept for each edit.** Each CLI edits files and asks for approval in its own terminal, and Neovim reloads the changed files. claudecode.nvim opens each Claude edit as a Neovim diff, as the [[VSCode]] extension does, and CodeCompanion shows a diff for every agent it drives.
			- **Recent activity.** sidekick.nvim's last commit was on 2026-09-08 and its last release, v2.3.0, on 2026-03-20. [[My/Pref/Dev/Tool/Prefer Well-Maintained Projects]] asks for a credible maintainer and healthy maintenance. sidekick.nvim clearly passes the first test. Its commits are worth checking again in a few months. claudecode.nvim and CodeCompanion both released in the last month.
