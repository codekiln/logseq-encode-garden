see-also:: [[My/AI/Rule/Managers-Hand-Work-to-Workers]], [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]], [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]], [[My/AI/Agent/Fleet]]

- When I ask agents to stop, for the night, while I'm away, before the computer suspends or before a usage limit runs out, every piece of work that has started is brought to a merged or saved state first. Only work still queued and unstarted waits for later.
- A started pull request is harder for me to remember than for an agent to finish. Work left half-written overnight comes back to me as a chore: a branch to find, a worker's context to rebuild, a change to reread.
- [[My Note]] [[2026-12-21 Mon]], relayed by garden-manager from the memory-hill-climb worker's pane: "stop for the night" means finish the in-flight pull requests to merge, not leave them unwritten.
- # What counts as started
	- Any work an agent has begun: an open worktree with edits, a pull request open or half-written, a page being drafted, a worker that has its brief.
	- Each is finished through its normal flow, such as [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]]: pull request, merge, cleanup and the fast-forward of `main`.
	- When something truly can't merge yet, such as a change waiting on my decision or on a failing check that isn't the agent's to fix, the agent saves it: it commits and pushes the branch, opens the pull request or a draft, writes in its work log what is left and why, and for a decision of mine brings it with the `bring-codekiln-a-decision` skill.
- # What waits
	- Work nobody has started: a queued issue, a next improvement, an idea from a worker's notes. Don't start new work after the stop request.
- # How a managing agent words a stop
	- A manager passing a stop on to workers says both halves: "finish and merge what you have in flight, then start nothing new." "Start no new work" on its own reads as "stop now" and leaves started work unwritten.
	- [[Example]] [[2026-12-21 Mon]]: garden-manager and encode-manager both worded that night's wind-down as "start no new work", and workers left pull requests unwritten.
	- Before reporting that the fleet has stopped, the manager checks that each worker's pull requests have merged or are saved as above, and names the saved ones to me in one line.
- # How it is checked
	- No mechanical check yet. The worker reaper on [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] keeps a worker's window open while any of its pull requests is open, so an unfinished one stays visible.
