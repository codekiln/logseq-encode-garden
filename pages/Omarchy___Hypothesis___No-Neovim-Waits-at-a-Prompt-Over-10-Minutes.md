logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: supported
since:: [[Omarchy/Log/26/12/28-Mon]]

- # Claim
	- With every known way into a prompt closed, no Neovim stays at a prompt for more than 10 minutes.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 858 · show a long message for 3 s instead of holding Neovim at Press ENTER](https://github.com/codekiln/dotfiles/pull/858): merged.
	- [codekiln/dotfiles#883 · tmux:ai-lazyvim --file on a new page leaves Neovim at W13](https://github.com/codekiln/dotfiles/issues/883) and [codekiln/dotfiles#878 · lsg:restart-nvims: catch a restarted Neovim held at a prompt](https://github.com/codekiln/dotfiles/issues/878): open.
	- The plan it comes from: [[Omarchy/Plan/Memory-Stable-Agent-and-Editor-Setup]].
- # Prediction
	- ## If right
		- The daily numbers' longest hold stays under 10 minutes every day.
	- ## If wrong
		- Any Neovim reported in mode `r` or another prompt for 10 minutes or more, which names a way in that is still open.
- # Deciding evidence
	- The watchdog's count of held Neovims and the daily longest hold.
	- A Neovim waiting on its status line can fail to answer within 2 s and look hung rather than held ([codekiln/dotfiles#943 · test whether a status line that waits on a slow command makes a held Neovim repeat its prompt](https://github.com/codekiln/dotfiles/issues/943#issuecomment-7933226262)), so a silent Neovim counts as a possible hold until its mode is read.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: written from the plan. Not tested yet. Open.
		- [[Omarchy/Log/26/12/28-Mon]]: the first daily summary to score it, from 97 samples over about 8 hours awake, recorded a longest hold of 0 s, and all 60 checks after an automatic Neovim restart passed. Supported, from open.
