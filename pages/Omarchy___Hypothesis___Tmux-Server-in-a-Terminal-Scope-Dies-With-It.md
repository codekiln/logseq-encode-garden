logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: supported
since:: [[2026-12-20 Sun]]
fix:: [codekiln/dotfiles PR 743 · run each tmux agent, its Neovim and the tmux server in their own systemd scopes](https://github.com/codekiln/dotfiles/pull/743), [codekiln/dotfiles PR 850 · tmux scopes: memory limits by role, and agents left outside a scope get one](https://github.com/codekiln/dotfiles/pull/850)

- # Claim
	- A tmux server started from a terminal stays in that terminal's scope, so when systemd-oomd ends the terminal's scope it ends every agent and Neovim in tmux at once. Panes opened before the server moved to its own scope stay behind in the terminal's scope.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 743 · run each tmux agent, its Neovim and the tmux server in their own systemd scopes](https://github.com/codekiln/dotfiles/pull/743): merged. Each agent, its Neovim and the tmux server get their own scope.
	- [codekiln/dotfiles PR 850 · tmux scopes: memory limits by role, and agents left outside a scope get one](https://github.com/codekiln/dotfiles/pull/850): merged. A manager started by hand gets a scope, and existing panes move with the server.
- # Prediction
	- ## If right
		- An oomd kill names one `app-tmux-<window>-*.scope` and the programs of that one window. No kill names a terminal's scope that holds agents or `app-tmux-server`.
	- ## If wrong
		- A kill names a terminal's scope (`app-ghostty-*`, `app-Hyprland-foot-*`) or `app-tmux-server`, and agents in other windows die with it.
- # Deciding evidence
	- The capture's list of scopes oomd ended and the process count of each, against the scope each running agent sat in just before.
- # History
	- [[2026-12-19 Sat]]: [[Omarchy/Incident/26/12/systemd-oomd-Killed-tmux-and-the-Restart-Changed-Its-Theme]]. oomd ended the foot terminal's scope, which held the tmux server and about sixteen agents. Supported.
	- [[2026-12-20 Sun]]: [[Omarchy/Incident/26/12/systemd-oomd-Killed-Idle-Managers-Before-the-Growing-Worker]]. Three managers started by hand before the server moved died with the Ghostty window's scope; workers in their own scopes survived. Supported.
	- [[Omarchy/Log/26/12/21-Mon]]: every scope oomd ended was a single worker or a Chrome. Not tested for terminals, consistent with the fix.
