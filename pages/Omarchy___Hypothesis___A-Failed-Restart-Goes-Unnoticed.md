logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: supported
since:: [[Omarchy/Log/26/12/21-Mon]]
fix:: [codekiln/dotfiles PR 866 · nvim:watchdog: report a Neovim held at a prompt, silent, or over 1 GB](https://github.com/codekiln/dotfiles/pull/866), [codekiln/dotfiles PR 868 · nvim:watchdog: ask a Neovim seen held at most once an hour](https://github.com/codekiln/dotfiles/pull/868), [codekiln/dotfiles PR 854 · lsg:restart-nvims: a changed lsg spec restarts idle Neovims](https://github.com/codekiln/dotfiles/pull/854)

- # Claim
	- When an automatic Neovim restart leaves the Neovim stuck, nothing tells anyone, so it stays stuck until it causes an incident.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 866 · nvim:watchdog: report a Neovim held at a prompt, silent, or over 1 GB](https://github.com/codekiln/dotfiles/pull/866) and [codekiln/dotfiles PR 868 · nvim:watchdog: ask a Neovim seen held at most once an hour](https://github.com/codekiln/dotfiles/pull/868): merged. A watchdog tells the main manager about a Neovim held at a prompt, silent, or over 1 GB.
	- Proposed, not filed yet: lsg:restart-nvims restarts a Neovim only when it is idle with no unsaved text, and checks it a minute later. [codekiln/dotfiles PR 854 · lsg:restart-nvims: a changed lsg spec restarts idle Neovims](https://github.com/codekiln/dotfiles/pull/854) is the restart behaviour this would change.
- # Prediction
	- ## If right
		- Every held or silent Neovim reaches the main manager within 15 minutes, and post-restart failures show in the daily numbers.
	- ## If wrong
		- A capture or a daily sample finds a Neovim held longer than 15 minutes that the watchdog never reported.
- # Deciding evidence
	- The watchdog's told-state file and the held-Neovim count in the daily numbers; the post-restart check's failures.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: lsg's probes got no answer from a manager's Neovim 20 times between 2026-12-20 15:29 and the 05:35 incident, and nothing reported it. Supported. Whether the watchdog fixes it is tested by the daily numbers.
