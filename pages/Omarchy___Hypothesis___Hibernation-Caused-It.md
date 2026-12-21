logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: refuted
since:: [[Omarchy/Log/26/12/21-Mon]]

- # Claim
	- Waking from hibernation loads memory back from disk all at once, and that load sets off the kill.
- # Fixes that rest on it
	- None.
- # Prediction
	- ## If right
		- The kernel log shows hibernation before an incident.
	- ## If wrong
		- The machine only suspends to RAM.
- # Deciding evidence
	- The kernel log's suspend lines and the swap device type.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: the kernel log reads "suspend entry (deep)", the machine has not hibernated since it booted on 2026-12-13, and swap is zram in RAM. Refuted. Waking still matters through [[Omarchy/Hypothesis/Timers-Bunched-at-Resume-Tip-It-Over]].
