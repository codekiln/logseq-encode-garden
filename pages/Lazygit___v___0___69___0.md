logseq-entity:: [[Logseq/Entity/Software/Version]]
up:: [[Lazygit]]
date-created:: [[2026-12-28 Mon]]

- # [Lazygit v0.69.0](https://github.com/jesseduffield/lazygit/releases/tag/v0.69.0)
	- Released 2026-12-25. Compared with [v0.68.0](https://github.com/jesseduffield/lazygit/releases/tag/v0.68.0).
	- # Breaking changes
		- On first launch after the update, lazygit shows a Breaking Changes dialog with these two entries. The text lives under the `"0.69.0"` key in [pkg/i18n/english.go](https://github.com/jesseduffield/lazygit/blob/v0.69.0/pkg/i18n/english.go).
		- ## Staged and unstaged files in separate sections
			- The files panel splits files into an unstaged section and a staged section. A file with both kinds of change appears in both, and the main view shows only the selected section's changes. `>` and `<` jump between the sections.
			- To get the single list back, set [[Lazygit/Option/gui.separateStagedAndUnstagedFiles]] to `false`.
			- Came in [jesseduffield/lazygit#6398 Show staged and unstaged files in separate sections](https://github.com/jesseduffield/lazygit/pull/6398).
		- ## The whole git graph shows fewer branches
			- The whole git graph (`ctrl+l` → Show other branches, in the commits view) now shows the local branches and their upstreams by default. Before, it showed every local and remote branch and every tag.
			- To get the old view back, set [[Lazygit/Option/git.log.wholeGraphBranches]] to `all`.
			- Came in [jesseduffield/lazygit#6410 Choose which branches the whole git graph shows](https://github.com/jesseduffield/lazygit/pull/6410), after [jesseduffield/lazygit#6388 Show only branches and tags in the whole git graph](https://github.com/jesseduffield/lazygit/pull/6388).
			- `e` on a branch or tag toggles whether the graph shows it, and lazygit remembers the choice after it quits ([jesseduffield/lazygit#6411](https://github.com/jesseduffield/lazygit/pull/6411)).
	- # Other changes worth knowing
		- A builtin diff renderer, similar to delta, is now the default ([jesseduffield/lazygit#6414](https://github.com/jesseduffield/lazygit/pull/6414)). A config that sets `git.diffRenderers` keeps its own renderer.
		- The branches panel renders branch logs with lazygit's own commit graph, one line per commit, so commit bodies no longer show ([jesseduffield/lazygit#6386](https://github.com/jesseduffield/lazygit/pull/6386)). The old output comes back with a `git.branchLogs` entry whose `customLogCommand` is `git log --graph --color=always --decorate --date=relative --pretty=medium {{branchName}} --`. `|` and `\` cycle through several branch logs.
		- Blame: `enter` on an added line goes back through history, `M` finds a moved line's match, and the ours and theirs hunks of a merge conflict can be blamed.
	- # [[My Notes]]
		- My lazygit config in [[My/Dotfiles]] (`chezmoi/dot_config/lazygit/config.yml`, deployed to `~/.config/lazygit/config.yml`) sets neither option as of [[2026-12-28 Mon]], so I get both new defaults. It sets `git.diffRenderers` to delta, so the new builtin renderer doesn't apply.
