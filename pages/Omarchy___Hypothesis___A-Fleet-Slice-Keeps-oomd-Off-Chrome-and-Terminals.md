logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: supported
since:: [[Omarchy/Log/26/12/31-Thu]]

- # Claim
	- With the tmux server and every agent and Neovim scope in a slice of their own beside `app.slice`, no oomd kill names Chrome or a terminal while `app.slice` itself is calm.
- # Fixes that rest on it
	- [codekiln/dotfiles#946 · fleet.slice with its own oomd rules](https://github.com/codekiln/dotfiles/issues/946): open.
	- The plan it comes from: [[Omarchy/Plan/Memory-Stable-Agent-and-Editor-Setup]].
- # Prediction
	- ## If right
		- Every oomd kill after the move names a scope in the fleet's slice, or comes while `app.slice` itself is over 60%.
	- ## If wrong
		- A capture shows oomd ending Chrome or a terminal while `app.slice`'s own pressure is under 60% and the fleet's slice is the one stalled.
- # Deciding evidence
	- Each kill's capture: the slice of the scope ended, and both slices' pressure at the time.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: at 18:44, a 150 MB test program held at a 100 MB soft ceiling in a throwaway slice read 55–86% full pressure in its own slice for 40 s, while `app.slice` read 0.00% and nothing was ended. Pressure adds up into the parent slice only, never into a sibling. Open until a real kill tests the move.
	- [[Omarchy/Log/26/12/31-Thu]]: at 17:49:58, in the first oomd kill since the move, the swap rule weighed 113 cgroups and ended a heavy job's scope in `fleet.slice`. `app.slice` read 0.00% pressure, and no Chrome or terminal was ended, though Chrome's scope held 1.9 GiB of swap. Supported, from open.
