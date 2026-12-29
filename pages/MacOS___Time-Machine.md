logseq-entity:: [[Logseq/Entity/Software/Feature]]
see-also:: [[My/Pref/Dev/Tool/git/Worktree]]

- # Time Machine
	- The backup system built into macOS. It copies the disk to a backup volume each hour and keeps local snapshots on the internal disk between backups.
	- ## Exclusions
		- `tmutil addexclusion <path>` sets a *sticky* exclusion: an extended attribute on the item itself, which needs no administrator and stays with the item when it is renamed. `tmutil addexclusion -p <path>` instead records a fixed path in the system preferences, and needs `sudo`.
		- `tmutil isexcluded <path>` prints `[Excluded]` or `[Included]`; `tmutil removeexclusion <path>` takes a sticky exclusion off.
		- An excluded folder's whole tree is skipped, so a folder made inside it later is skipped too, and nothing inside it can be put back into the backup on its own.
		- Adding an exclusion while a backup runs doesn't interrupt it; the next backup honors it.
		- [[Example]] [[My/Pref/Dev/Tool/git/Worktree]] keeps temporary worktrees out of the backup by excluding the folders that hold them.
