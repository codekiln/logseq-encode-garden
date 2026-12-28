logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: supported
since:: [[2026-12-20 Sun]]
fix:: [codekiln/dotfiles PR 857 · lsg pickup: skip a Neovim that can't answer, and keep notices to one line](https://github.com/codekiln/dotfiles/pull/857), [codekiln/dotfiles PR 858 · show a long message for 3 s instead of holding Neovim at Press ENTER](https://github.com/codekiln/dotfiles/pull/858)

- # Claim
	- When lsg:update restarts a Neovim, a startup notice longer than the command line (the unsaved-text notice from swap-file recovery) stops it at Press ENTER, with nobody there to answer.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 857 · lsg pickup: skip a Neovim that can't answer, and keep notices to one line](https://github.com/codekiln/dotfiles/pull/857): merged. Notices stay to one line.
	- [codekiln/dotfiles PR 858 · show a long message for 3 s instead of holding Neovim at Press ENTER](https://github.com/codekiln/dotfiles/pull/858): merged. A long message never waits for Enter.
- # Prediction
	- ## If right
		- No Neovim restarted by lsg:restart-nvims is at a prompt a minute after the restart.
	- ## If wrong
		- A restarted Neovim is held at a prompt after the fixes, from this or another message.
- # Deciding evidence
	- The post-restart health check, once it exists, and every Neovim's mode in the capture.
- # History
	- [[2026-12-20 Sun]]: the three held Neovims all stopped at the unsaved-text notice after the 15:29 restart. Supported.
	- [[Omarchy/Log/26/12/21-Mon]]: the 2026-12-21 incident grew from that held Neovim. Supported.
	- [[Omarchy/Log/26/12/21-Mon]]: with the deployed message setting from PR 858, a 15-line startup notice in a repro cleared itself in about 3 s instead of holding. The fix does what it promises in a repro; the post-restart check will test it on real restarts.
	- [[Omarchy/Log/26/12/22-Tue]]: the lsg update restarted 8 Neovims between 14:00:03 and 14:00:45. All 8 answered the watchdog's 14:10 check, and none was held. Supported; status unchanged.
