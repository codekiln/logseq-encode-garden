logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: supported
since:: [[Omarchy/Log/26/12/21-Mon]]
fix:: [codekiln/dotfiles PR 867 · tmux scopes: no scope held at MemoryHigh while oomd avoids it](https://github.com/codekiln/dotfiles/pull/867)

- # Claim
	- Time a scope spends waiting at its soft memory ceiling counts in the pressure of every slice above it, so one throttled Neovim can push `app.slice` over oomd's 60% rule and get its neighbours ended.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 867 · tmux scopes: no scope held at MemoryHigh while oomd avoids it](https://github.com/codekiln/dotfiles/pull/867): merged. No scope keeps a soft ceiling while oomd avoids it; only the hard ceiling stays.
- # Prediction
	- ## If right
		- After the fix is applied, no scope under `app.slice` has `memory.high` below `memory.max`, and no pressure kill's capture shows a scope with a rising `high` count.
	- ## If wrong
		- A pressure kill's capture shows the top pressure in a scope with no soft ceiling, which would mean something else drives the slice's pressure.
- # Deciding evidence
	- Each scope's `memory.high`, `memory.events` and `memory.pressure` in the capture; the daily peak of `app.slice` pressure.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: the incident and the [codekiln/dotfiles#862 · MemoryHigh with avoid makes oomd kill siblings](https://github.com/codekiln/dotfiles/issues/862) repro (held scope 56–61%, hard-ceiling-only 0%). Supported.
	- [[Omarchy/Log/26/12/21-Mon]]: at 18:44, a 150 MB test program held at a 100 MB soft ceiling in a throwaway slice read 55–86% full pressure in its own slice for 40 s, while `app.slice` beside it read 0.00% and nothing was ended. The waiting adds up into the parent slice, not into siblings. Supported.
