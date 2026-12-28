logseq-entity:: [[Logseq/Entity/Software/Option]]
up:: [[Lazygit]]
date-created:: [[2026-12-28 Mon]]

- # `gui.separateStagedAndUnstagedFiles`
	- Boolean, default `true`. Added in [[Lazygit/v/0/69/0]].
	- When `true`, the files panel shows files with unstaged changes and files with staged changes in two sections. A file that has both appears in both. The main view shows only the selected row's section, so `gui.splitDiff` doesn't apply to the files panel.
	- When `false`, the files panel shows the single list of files it showed before v0.69.0.
	- ```yaml
	  gui:
	    separateStagedAndUnstagedFiles: false
	  ```
	- Source: [pkg/config/user_config.go at v0.69.0](https://github.com/jesseduffield/lazygit/blob/v0.69.0/pkg/config/user_config.go) and [docs/Config.md at v0.69.0](https://github.com/jesseduffield/lazygit/blob/v0.69.0/docs/Config.md).
