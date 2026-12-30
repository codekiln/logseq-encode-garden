logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: open
since:: [[Omarchy/Log/26/12/30-Wed]]
fix:: [codekiln/dotfiles#1197 · memory budget: Agent scope over its budget](https://github.com/codekiln/dotfiles/issues/1197)

- # Claim
	- Agents and Neovims now run under role ceilings. Outside tests, the only processes a hard memory limit still ends are heavy jobs in scopes of their own, when the ceiling their caller declared is set below what the job needs. No agent, Neovim, terminal, Chrome or tmux server is ended.
	- It narrows [[Omarchy/Hypothesis/No-Backstop-Fires-in-a-Week]], which the kill on [[Omarchy/Log/26/12/30-Wed]] refuted.
- # Fixes that rest on it
	- [codekiln/dotfiles#1197 · memory budget: Agent scope over its budget](https://github.com/codekiln/dotfiles/issues/1197): open. A standard command that starts a heavy job in a scope of its own, with a ceiling the caller declares.
- # Prediction
	- ## If right
		- Over the next 7 days, every kernel or oomd kill in the captures and the daily numbers names either a test scope or a heavy job's own scope, and the job's peak in that scope equals its ceiling.
	- ## If wrong
		- A kill names an agent's or a Neovim's `app-tmux-*` scope, a terminal's scope, Chrome, or the tmux server's scope.
- # Deciding evidence
	- The `oom_memcg` and `task_memcg` that the kernel log names for each kill, the role of the scope ended, and the daily numbers' kills by rule and scope.
- # History
	- [[Omarchy/Log/26/12/30-Wed]]: written from the 15:30:17 kill. A Logseq export's headless Chrome was ended at its own scope's 1 GB ceiling, with a peak of 1 GB, and nothing else was ended. Two worker scopes reached their 8 GiB ceilings without a kill. Consistent. Open until a week of kills tests it.
