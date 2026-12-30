logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: supported
since:: [[Omarchy/Log/26/12/30-Wed]]
fix:: [codekiln/dotfiles PR 850 · tmux scopes: memory limits by role, and agents left outside a scope get one](https://github.com/codekiln/dotfiles/pull/850), [codekiln/dotfiles PR 867 · tmux scopes: no scope held at MemoryHigh while oomd avoids it](https://github.com/codekiln/dotfiles/pull/867)

- # Claim
	- With only a hard memory ceiling (`MemoryMax`) and no swap for the scope, a runaway is ended by the kernel inside its own box when it reaches the ceiling, before oomd ends anything else.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 850 · tmux scopes: memory limits by role, and agents left outside a scope get one](https://github.com/codekiln/dotfiles/pull/850) and [codekiln/dotfiles PR 867 · tmux scopes: no scope held at MemoryHigh while oomd avoids it](https://github.com/codekiln/dotfiles/pull/867): merged. 3 GB hard ceiling on Neovim scopes, role-based ceilings on agent scopes.
- # Prediction
	- ## If right
		- The next runaway shows as an `oom_kill` in its own scope's `memory.events`, the kernel log names it, and oomd ends nothing else in the same five minutes.
	- ## If wrong
		- A scope grows to its ceiling and stalls without being ended, or oomd ends a neighbour while one scope sits near its ceiling.
- # Deciding evidence
	- Each scope's `memory.events` `max` and `oom_kill` counts in the capture, and the kernel log; the daily count of kernel kills by scope.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: not tested by an incident. The [codekiln/dotfiles#862 · MemoryHigh with avoid makes oomd kill siblings](https://github.com/codekiln/dotfiles/issues/862) repro ended a runaway in its own scope in 47 ms.
	- [[Omarchy/Log/26/12/30-Wed]]: at 15:30:17 the kernel ended a headless Chrome in a Logseq export at its own scope's 1 GB hard ceiling, with no swap for the scope. The kernel log named the scope, `app.slice` counted the one `oom_kill`, and oomd ended nothing. It's the first real job, not a test, to be ended at its ceiling. Two worker scopes in `fleet.slice` had reached their 8 GiB ceilings without a kill. The kernel reclaimed memory to keep them under it, and they waited 0.03 s and 0.45 s in all, which isn't a stall. Supported, from open.
