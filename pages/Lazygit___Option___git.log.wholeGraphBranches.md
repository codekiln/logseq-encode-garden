logseq-entity:: [[Logseq/Entity/Software/Option]]
up:: [[Lazygit]]
date-created:: [[2026-12-28 Mon]]

- # `git.log.wholeGraphBranches`
	- Chooses which branches the whole git graph shows besides the checked-out branch. Added in [[Lazygit/v/0/69/0]].
	- Values:
		- `upstream`: the upstream of the checked-out branch.
		- `local`: the local branches.
		- `localAndUpstreams`, the default: the local branches and their upstreams.
		- `localAndRemote`: the local and remote branches.
		- `all`: the local and remote branches and the tags. This is what the whole graph showed before v0.69.0.
	- Inside lazygit, `ctrl+l` in the commits view opens the Log menu, where Which other branches to show changes it. `git.log.showWholeGraph: true` shows the whole graph by default.
	- ```yaml
	  git:
	    log:
	      wholeGraphBranches: all
	  ```
	- Source: [pkg/config/user_config.go at v0.69.0](https://github.com/jesseduffield/lazygit/blob/v0.69.0/pkg/config/user_config.go) and [docs/Config.md at v0.69.0](https://github.com/jesseduffield/lazygit/blob/v0.69.0/docs/Config.md).
