logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: open
since:: [[Omarchy/Log/26/12/21-Mon]]
fix:: [codekiln/dotfiles PR 850 · tmux scopes: memory limits by role, and agents left outside a scope get one](https://github.com/codekiln/dotfiles/pull/850), [codekiln/dotfiles PR 867 · tmux scopes: no scope held at MemoryHigh while oomd avoids it](https://github.com/codekiln/dotfiles/pull/867)

- # Claim
	- Marking a manager's scope `ManagedOOMPreference=avoid` makes oomd pass over it while it has other choices, so managers outlive the workers around them.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 850 · tmux scopes: memory limits by role, and agents left outside a scope get one](https://github.com/codekiln/dotfiles/pull/850): merged. `avoid` on manager scopes, including their Neovims.
	- [codekiln/dotfiles PR 867 · tmux scopes: no scope held at MemoryHigh while oomd avoids it](https://github.com/codekiln/dotfiles/pull/867): merged. `avoid` on the manager's agent only, not its Neovim.
- # Prediction
	- ## If right
		- No oomd kill ends a manager's agent while a worker scope or another app is still running.
	- ## If wrong
		- oomd ends a manager's agent first, or the `avoid` mark keeps a growing box alive while oomd ends its neighbours, as it did on 2026-12-21.
- # Deciding evidence
	- Which scopes carry `avoid` in the capture, and the role of each scope oomd ended.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: managers survived while five other boxes were ended. But `avoid` on a held Neovim is what made oomd end the boxes beside it. Not settled; the narrower mark from [codekiln/dotfiles PR 867 · tmux scopes: no scope held at MemoryHigh while oomd avoids it](https://github.com/codekiln/dotfiles/pull/867) is still untested.
