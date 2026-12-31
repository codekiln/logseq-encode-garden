logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: open
since:: [[Omarchy/Log/26/12/31-Thu]]

- # Claim
	- When an lsg update restarts every idle Neovim in one pass, each restarted Neovim starts its language servers soon after it starts, and 40 or so restarts in a few minutes use up the memory and swap that were free. oomd's swap rule then ends whichever fleet box holds the most swap.
	- It narrows [[Omarchy/Hypothesis/Timers-Bunched-at-Resume-Tip-It-Over]], which the kill on [[Omarchy/Log/26/12/31-Thu]] refuted. The burst that tips the machine over can come from a timer with no resume.
- # Fixes that rest on it
	- Proposed, not filed yet: restart Neovims a few at a time after an lsg update, and pause while memory available is under a floor. It would change the restart behaviour from [codekiln/dotfiles PR 854 · lsg:restart-nvims: a changed lsg spec restarts idle Neovims](https://github.com/codekiln/dotfiles/pull/854), which is merged.
	- Related: [codekiln/dotfiles#888 · Agent-launched Neovims start language servers on first use](https://github.com/codekiln/dotfiles/pull/888) makes language servers wait for first use. Whether a restarted Neovim keeps to that is part of what this tests.
- # Prediction
	- ## If right
		- On the next lsg update that restarts 20 or more Neovims, memory available falls by 5 GiB or more between the 5-minute samples before and after the restarts, and a capture taken during them shows language servers in the scopes of restarted Neovims.
	- ## If wrong
		- An lsg update restarts 20 or more Neovims and memory available falls by less than 1 GiB across it, or the restarted Neovims hold no language server until someone uses them.
- # Deciding evidence
	- The 5-minute samples' memory available and swap on either side of each lsg update, the restart times in the unit log, and the processes in each Neovim scope in the capture.
- # History
	- [[Omarchy/Log/26/12/31-Thu]]: written from the 17:49:58 oomd kill. The lsg update started at 17:45:05 and restarted 42 Neovims, about one every 7 s from 17:45:18 to 17:49:55. Memory available fell from 14.3 GiB at 17:45:05 to 3.1 GiB at 17:50:00, swap rose from 4.5 to 7.0 GiB, and oomd's swap rule ended a heavy job's scope 4 min 40 s into the restarts. Each restarted worker Neovim's scope held a TypeScript server and Copilot's server, about 270 MB resident each. The job ended had a 1.9 GB peak, too small to account for the fall on its own. An earlier rise in swap, from 3.0 to 5.8 GiB between 16:30 and 16:40, had no restart wave the capture could see. Open.
