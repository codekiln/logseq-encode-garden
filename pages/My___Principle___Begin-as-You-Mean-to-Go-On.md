see-also:: [[My/Principle/Follow Ratchet Migrations]], [[My/Principle/Declarative over Imperative]], [[My/Principle/Prefer-Modular-Solutions]], [[My/Principle/Compounding-Human-Attention]]

- # Begin as You Mean to Go On
	- In my own words, on [[2027-01-01 Fri]]:
		- > begin as you mean to go on
		- > if you intend to end up with a system that behaves certain principles, then you start out behaving with a system that adheres to those principles.
	- **Paraphrase:** the first small version of a system already follows the principles the finished system will follow. Each later step adds to that version, and no part of it has to be replaced.
- # How small the first version can be
	- The first version stays small. It can have one feature out of the many I expect to build, as long as that one feature works the way the rest will.
	- The principle doesn't mean overbuilding, where every final feature gets built on day one. It means the little I build first follows the same rules as everything I build after it.
- # Example: the first backup
	- I want my files backed up on a schedule, to more than one place, and restorable on a new machine. On day one I have time to back up one folder.
	- I back up that one folder with the backup tool and the configuration I plan to keep, so the very first backup already runs through the reusable system.
	- The shortcut would be a one-off copy script. It works that day, but it becomes a second way of backing up that I later have to find, compare with the real system and retire.
	- Later I add more folders, the schedule and the offsite copy to the same configuration. The first backup never needs to be redone.
- # How it relates to my other principles
	- [[My/Principle/Follow Ratchet Migrations]] is how I recover when a system started out the other way: new work uses the new approach, and old parts move over as they change. A system whose first version already follows its final principles has nothing to migrate.
	- [[My/Principle/Declarative over Imperative]] is my preference for describing what should be true. When the finished system works that way, the first version does too. The first backup is a configuration that names the folder, not a script of copy commands.
	- [[My/Principle/Prefer-Modular-Solutions]] is my preference for a module with its own defaults and options. The first version already uses the module the finished system will use, so I never have to pull pasted code back out.
	- [[My/Principle/Compounding-Human-Attention]] says each minute of a person's attention should leave the system better. Attention I spend on the first version carries into the finished system. Attention spent on a throwaway version is spent twice, once to build it and once to replace it.
