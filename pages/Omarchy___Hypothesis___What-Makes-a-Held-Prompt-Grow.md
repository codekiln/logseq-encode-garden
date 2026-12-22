logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: open
since:: [[Omarchy/Log/26/12/21-Mon]]

- # Claim
	- Something outside Neovim's own startup repeats the Press ENTER prompt in a held Neovim many times a second, and each repeat leaves a copy behind. On Neovim 0.13 one trigger is now known, a UI that draws messages itself attaching while Neovim is held; this page stays open for whatever else repeats the prompt, and for why the real Neovim grew a thousand times slower than that repro.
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
	- [[Omarchy/Log/26/12/21-Mon]]: a status line that waits on a slow command, the lead from the capture's repeated `ps` (each run 2–3 s under the throttle), is ruled out in a repro ([codekiln/dotfiles#943 · test whether a status line that waits on a slow command makes a held Neovim repeat its prompt](https://github.com/codekiln/dotfiles/issues/943#issuecomment-7933226262)). Neovim 0.13.0 with the deployed LazyVim setup, held at Press ENTER, with a lualine component running `sleep 2` through `vim.system():wait()` every 5 s, as sidekick's status check does, or on every evaluation. Six 5-minute runs, with and without the component and noice, each rose 6–8 MB once in the first three minutes and then held at 40–44 MB of private memory, the controls included. The component ran 55 to 155 times while held. Open.
	- [[Omarchy/Log/26/12/21-Mon]]: in the same repro, a Neovim waiting on every status-line evaluation didn't answer within 2 s, so it looks hung to the watchdog and the idle check.
	- [[Omarchy/Log/26/12/21-Mon]]: the trigger is found for Neovim 0.13: a UI that draws messages itself, attached while Neovim is held: [[Omarchy/Hypothesis/A-Messages-UI-Attached-at-Press-ENTER-Spins-Neovim-0-13]]. It grows about 65 MB a second against the real one's 50 MB a minute, so this page stays open for what slowed it or for a second cause.
