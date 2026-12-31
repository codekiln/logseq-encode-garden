logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: refuted
since:: [[Omarchy/Log/26/12/31-Thu]]
fix:: [codekiln/dotfiles#864 · spread timers that fire together at resume from suspend](https://github.com/codekiln/dotfiles/issues/864)

- # Claim
	- Timers that missed their time during sleep all fire within a second of waking, and the burst of work, on top of a box already near its ceiling, sets off the kill.
- # Fixes that rest on it
	- [codekiln/dotfiles#864 · spread timers that fire together at resume from suspend](https://github.com/codekiln/dotfiles/issues/864): open.
- # Prediction
	- ## If right
		- Kills and pressure peaks cluster in the 10 minutes after a resume. After timers are spread, the peak `app.slice` pressure in the 10 minutes after a resume is no higher than at other times of day.
	- ## If wrong
		- Kills come with no resume in the hour before them, or pressure after a resume is no higher than at other times.
- # Deciding evidence
	- The capture's uptime, last resume time and timers fired in the last 30 minutes; the daily numbers' peak pressure after each resume.
- # History
	- [[2026-12-19 Sat]]: the computer resumed at 04:07; oomd fired at 04:15. Consistent.
	- [[Omarchy/Log/26/12/21-Mon]]: resume at 05:35:31, six timers within a second, first kill at 05:39:52. Consistent, but the held Neovim was already near its ceiling. Not settled.
	- [[Omarchy/Log/26/12/31-Thu]]: at 17:49:58 oomd's swap rule ended a heavy job's scope with no resume in the 1 day 22 h 37 min since boot. A burst did come first, but it was the lsg update restarting 42 Neovims from 17:45:18, not timers firing at a resume. Memory available fell from 14.3 to 3.1 GiB across it. Refuted. The narrower claim is [[Omarchy/Hypothesis/An-lsg-Update-Restart-Wave-Uses-Up-Memory]].
