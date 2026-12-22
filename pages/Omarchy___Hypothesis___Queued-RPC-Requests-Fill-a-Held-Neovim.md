logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: refuted
since:: [[Omarchy/Log/26/12/21-Mon]]
fix:: [codekiln/dotfiles PR 857 · lsg pickup: skip a Neovim that can't answer, and keep notices to one line](https://github.com/codekiln/dotfiles/pull/857)

- # Claim
	- A Neovim held at a prompt queues the requests other programs send it and never runs them, and the queue is what grows.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 857 · lsg pickup: skip a Neovim that can't answer, and keep notices to one line](https://github.com/codekiln/dotfiles/pull/857): merged. lsg pickup skips a Neovim that can't answer. It is still worth keeping, for other reasons.
- # Prediction
	- ## If right
		- The heap of a held Neovim is mostly request payloads, and growth follows the rate of requests.
	- ## If wrong
		- The heap is something else, or a flood of requests adds nothing.
- # Deciding evidence
	- A heap dump of a held Neovim, and a repro that sends requests to one.
- # History
	- [[2026-12-20 Sun]]: a held Neovim grew with no reads at all. Contradicted.
	- [[Omarchy/Log/26/12/21-Mon]]: the heap held copies of the Press ENTER prompt, not requests, and 35,033 requests in 120 s added 0.5 MB once. Refuted. The day page's first account of the incident rested on this claim.
	- [[Omarchy/Log/26/12/21-Mon]]: the prompt copies are Neovim showing the prompt again, each sent to a UI that draws messages: [[Omarchy/Hypothesis/A-Messages-UI-Attached-at-Press-ENTER-Spins-Neovim-0-13]]. Refuted still.
