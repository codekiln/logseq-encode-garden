logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: refuted
since:: [[Omarchy/Log/26/12/21-Mon]]

- # Claim
	- systemd-oomd ends programs only when memory or swap runs short.
- # Fixes that rest on it
	- None now. The early fixes treated each incident as a shortage, and the 2026-12-21 incident showed they could not stop a pressure kill.
- # Prediction
	- ## If right
		- Every kill comes with memory or swap close to full.
	- ## If wrong
		- A kill comes with plenty of memory available.
- # Deciding evidence
	- `MemAvailable` and swap use in the capture, and which oomd rule the kill's log line names.
- # History
	- [[2026-12-19 Sat]] and [[2026-12-20 Sun]]: swap was full both times. Supported.
	- [[Omarchy/Log/26/12/21-Mon]]: 15 of 31 GiB was free and swap was at 1.8 of 8 GiB; oomd fired on `app.slice` waiting 60% of its time for memory. Refuted. Replaced by [[Omarchy/Hypothesis/MemoryHigh-Throttling-Spills-Pressure-Into-app-slice]].
