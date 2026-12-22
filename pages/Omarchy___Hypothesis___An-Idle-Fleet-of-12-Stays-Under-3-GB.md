logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: open
since:: [[Omarchy/Log/26/12/21-Mon]]

- # Claim
	- With language servers started only on first use, a fleet of 12 idle agent windows, each with a Neovim beside its agent, holds under 3 GB of program memory.
- # Fixes that rest on it
	- [codekiln/dotfiles#881 · Language servers in agent-launched Neovims cost 6.3 GB](https://github.com/codekiln/dotfiles/issues/881), with [codekiln/dotfiles#888 · Agent-launched Neovims start language servers on first use](https://github.com/codekiln/dotfiles/pull/888).
	- The plan it comes from: [[Omarchy/Plan/Memory-Stable-Agent-and-Editor-Setup]].
- # Prediction
	- ## If right
		- On a day with 12 or more agent windows and none typed in for an hour, the daily numbers show the fleet's program memory under 3 GB, counted as each process's private memory or its proportional share (Pss), never its resident size.
	- ## If wrong
		- An idle fleet of 12 measures 3 GB or more in private memory or Pss.
- # Deciding evidence
	- The daily numbers' fleet total, counted from each scope's `memory.stat` and each process's `smaps_rollup`.
	- Resident size counts pages shared with other processes, such as a program's own binary, in every process that maps them. Each `mise` parent of a message listener read 63 MB resident and held about 10 MB of its own, and the 0.94 GB first counted for 11 listeners came from that overcount ([codekiln/dotfiles PR 949 · start message listeners without mise as their parent](https://github.com/codekiln/dotfiles/pull/949)). Budgets on these pages are private memory or Pss.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: an agent's Neovim nobody typed in went from about 690 MB of language servers to none once they started on first use ([codekiln/dotfiles#881 · Language servers in agent-launched Neovims cost 6.3 GB](https://github.com/codekiln/dotfiles/issues/881)). The fleet total is not measured yet. Open.
