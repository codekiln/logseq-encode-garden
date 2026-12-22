logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- A stop request, whether for the night, while I'm away, before a suspend or before a usage limit, now means every agent brings each started piece of work to a merged or saved state first, and only unstarted queued work waits. A manager passing a stop to workers says both halves.
- ## Why
	- On the night of 2026-12-21, in the memory-hill-climb worker's pane, relayed by garden-manager: "stop for the night" means finish the in-flight pull requests to merge, not leave them unwritten, because a pull request is harder for me to remember than for agents to finish.
	- That night garden-manager and encode-manager both worded the wind-down as "start no new work", and workers left in-flight pull requests unwritten.
- ## Where it lives
	- [[My/AI/Rule/Stop-Means-Finish-In-Flight-Work]] holds the rule, linked from [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]].
	- [logseq-encode-garden#955 Stop requests mean finishing in-flight work before stopping](https://github.com/codekiln/logseq-encode-garden/pull/955) adds the rule and this page.
- ## How it is checked
	- No mechanical check yet. The worker reaper keeps a worker's window open while any of its pull requests is open, so an unfinished one stays visible.
