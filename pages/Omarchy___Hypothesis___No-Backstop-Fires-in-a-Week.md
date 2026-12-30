logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: refuted
since:: [[Omarchy/Log/26/12/30-Wed]]

- # Claim
	- With budgets, alerts and the fixes above in place, no hard memory limit ends a process in a week. A limit that fires has an issue the same day.
- # Fixes that rest on it
	- [codekiln/dotfiles#939 · open an issue at each kernel or oomd kill](https://github.com/codekiln/dotfiles/issues/939): open.
	- The plan it comes from: [[Omarchy/Plan/Memory-Stable-Agent-and-Editor-Setup]].
- # Prediction
	- ## If right
		- Seven days in a row of daily numbers with no kernel or oomd kill.
	- ## If wrong
		- Any kill in a week, or a kill with no issue by the end of its day.
- # Deciding evidence
	- The daily numbers' kills by rule and scope, and the issues opened for them.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: written from the plan. Not tested yet. Open.
	- [[Omarchy/Log/26/12/30-Wed]]: at 15:30:17 a hard limit ended a process during real work. The kernel ended a headless Chrome in a Logseq export at its scope's 1 GB ceiling, 9 days after the claim was written. Each kill before it since 2026-12-22 was a test reaching its limit on purpose. Whether it got an issue by the end of its day is left to the next morning's run. If the 1 GB was set on purpose to find where the export fails, this was a test kill and the status goes back to open. Refuted. The narrower claim is [[Omarchy/Hypothesis/Kills-Come-Only-From-Heavy-Job-Ceilings]].
