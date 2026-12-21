logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: open
since:: [[Omarchy/Log/26/12/21-Mon]]

- # Claim
	- Something outside Neovim's own startup repeats the Press ENTER prompt in a held Neovim many times a second, and each repeat leaves a copy behind. No repro has found the trigger: every one tried leaves a held Neovim flat.
- # Fixes that rest on it
	- None yet. The no-prompt setting in [codekiln/dotfiles PR 858 · show a long message for 3 s instead of holding Neovim at Press ENTER](https://github.com/codekiln/dotfiles/pull/858) keeps a Neovim from holding at the prompt at all, so the trigger matters only if a Neovim is held some other way.
- # Prediction
	- ## If right
		- A live held Neovim that is growing grows in step with one input reaching it, such as a kind of request or event, and stops growing when that input stops.
	- ## If wrong
		- A live held Neovim grows at the same rate with every input to it stopped, which would point at Neovim's own redraw loop rather than anything outside it.
- # Deciding evidence
	- Only a live held Neovim, sampled as it grows: its memory every 10 seconds beside a record of what reaches it. Recording what reaches a running Neovim needs a permission the automatic capture doesn't have yet; whether to grant it is an open decision.
	- The watchdog report of a held Neovim over 1 GB is the moment to sample it.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: ruled out in the repros, each flat or about 0.3 kB/s against about 50 MB/min in the real one: RPC probes (35,033 requests in 120 s added 0.5 MB once), focus events, resizes and mouse moves at 20 a second, a once-a-second process-list timer, and turning off lsg, the Copilot language server or sidekick. Open.
	- [[Omarchy/Log/26/12/21-Mon]]: a held Neovim started by `:restart`, the leading candidate, stayed at 36.3–36.8 MB over 250 s, and 33,987 `checktime` calls in 120 s moved it from 36.4 to 36.9 MB. Every repro trigger tried is ruled out. Open.
