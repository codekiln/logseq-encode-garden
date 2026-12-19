logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Logseq/Task]]

- # In [[lsg]] [[LazyVim]] plugin, how can I toggle the status of a todo to the next stage?
	- ## [[AI Answer]]
		- **Short answer:** press `\t` (`<localleader>t`) in normal mode to advance the block under the cursor to its next task state (`TODO` → `DOING` → `DONE`), or in visual mode to advance every block in the selection. The equivalent Ex command is `:Lsg task`.
		- [[Answer/Official]] from [logseq-gardener Neovim Cheat Sheet](https://github.com/codekiln/logseq-gardener/blob/main/logseq-gardener-docs/pages/lsg___Ref___Neovim%20Cheat%20Sheet.md) and [lua/lsg/init.lua](https://github.com/codekiln/logseq-gardener/blob/main/lua/lsg/init.lua)
		- ## Keys and commands
			- | Action | LazyVim | In Logseq |
			  | --- | --- | --- |
			  | Cycle the block (or visual selection) to its next task state | `\t` (`<localleader>t`) | `Ctrl-Enter` |
			  | Run the same command by name | `:Lsg task` | |
			  | Insert a specific marker while typing | `/todo`, `/doing`, `/done` | `/` |
		- ## How cycling behaves
			- `:Lsg task` calls the `lsg.cycleTask` LSP command in `lsg lsp`.
			- On a plain block without a marker, it adds the first marker of the garden's workflow (`TODO`, or `NOW` depending on `:preferred-workflow` in `logseq/config.edn`).
			- On a task block, it advances to the next stage (`TODO` → `DOING` → `DONE`).
			- When time tracking is enabled in the garden, moving into `DOING` opens a `CLOCK:` line in the block's logbook, and moving to `DONE` closes it.
			- In visual mode, `\t` (or `:'<,'>Lsg task`) cycles every block in the selected range.
			- The keymap can be remapped or disabled via `opts.keys.task` in `require("lsg").setup(...)` (setting `task = false` leaves it unset).
