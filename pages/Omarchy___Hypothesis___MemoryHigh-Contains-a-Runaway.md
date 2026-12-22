logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: refuted
since:: [[Omarchy/Log/26/12/21-Mon]]
fix:: [codekiln/dotfiles PR 850 · tmux scopes: memory limits by role, and agents left outside a scope get one](https://github.com/codekiln/dotfiles/pull/850), [codekiln/dotfiles PR 867 · tmux scopes: no scope held at MemoryHigh while oomd avoids it](https://github.com/codekiln/dotfiles/pull/867)

- # Claim
	- A soft memory ceiling (`MemoryHigh`) on a scope, below its hard ceiling, slows a runaway inside its own box so it can't hurt the boxes beside it.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 850 · tmux scopes: memory limits by role, and agents left outside a scope get one](https://github.com/codekiln/dotfiles/pull/850): merged. Put `MemoryHigh=2G` on each Neovim scope.
	- [codekiln/dotfiles PR 867 · tmux scopes: no scope held at MemoryHigh while oomd avoids it](https://github.com/codekiln/dotfiles/pull/867): merged. Removed it after this claim was refuted.
- # Prediction
	- ## If right
		- A scope held at `MemoryHigh` slows down, and `app.slice` pressure stays low.
	- ## If wrong
		- A scope held at `MemoryHigh` raises the pressure of `app.slice`, and oomd acts on the slice.
- # Deciding evidence
	- The held scope's `memory.events` `high` count and `memory.pressure`, against `app.slice`'s `memory.pressure`.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: a manager's Neovim box sat at its 2 GB soft ceiling, was slowed 2.2 million times and waited on memory 60–67% of the time; `app.slice` read 61–75% from it, and oomd ended five neighbours. The [codekiln/dotfiles#862 · MemoryHigh with avoid makes oomd kill siblings](https://github.com/codekiln/dotfiles/issues/862) repro showed a held scope adding 56% full pressure to its slice and a hard-ceiling-only scope 0%. Refuted.
