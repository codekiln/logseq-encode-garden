logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: supported
since:: [[2026-12-20 Sun]]
fix:: [codekiln/dotfiles PR 850 · tmux scopes: memory limits by role, and agents left outside a scope get one](https://github.com/codekiln/dotfiles/pull/850), [codekiln/dotfiles PR 867 · tmux scopes: no scope held at MemoryHigh while oomd avoids it](https://github.com/codekiln/dotfiles/pull/867)

- # Claim
	- When systemd-oomd's swap rule fires, it ends the box using the most swap, not the one growing fastest. Long-running idle boxes, whose memory has moved to swap, go before the box at fault.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 850 · tmux scopes: memory limits by role, and agents left outside a scope get one](https://github.com/codekiln/dotfiles/pull/850): merged. Hard memory ceilings on worker scopes, so a runaway is ended by the kernel inside its own box before swap fills.
	- [codekiln/dotfiles PR 867 · tmux scopes: no scope held at MemoryHigh while oomd avoids it](https://github.com/codekiln/dotfiles/pull/867): merged. Keeps that hard ceiling and drops the soft one.
- # Prediction
	- ## If right
		- On a swap-rule kill, the first scope ended has the highest swap use in the capture.
	- ## If wrong
		- The first scope ended on a swap-rule kill is not the one with the most swap.
- # Deciding evidence
	- Each scope's `memory.swap.current` in the capture, and the order oomd ended them in.
- # History
	- [[2026-12-19 Sat]]: [[Omarchy/Incident/26/12/systemd-oomd-Killed-tmux-and-the-Restart-Changed-Its-Theme]]. The foot scope ended had a 5.6 GB swap peak. Supported.
	- [[2026-12-20 Sun]]: [[Omarchy/Incident/26/12/systemd-oomd-Killed-Idle-Managers-Before-the-Growing-Worker]]. Idle managers and Steam went before the 17.1 GB worker. Supported.
	- [[Omarchy/Log/26/12/21-Mon]]: the pressure rule fired, not the swap rule. Not tested.
