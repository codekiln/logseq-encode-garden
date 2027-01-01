logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- Each computer runs `fleet:watch` on a timer. It checks the computer's agents with scripts, tells the main manager of anything new, and writes a health record of counts and ages, per [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]]. That record stayed on the computer it described.
- ## Complication
	- When a computer slept, lost a timer or lost its main manager, nothing noticed, because whatever would notice was on that computer too. On 2026-12-31 I had to sign in to my Omarchy desktop to find out what had gone wrong there that day. At 18:37 I called that a system failure.
- ## Question
	- How does something off the computer notice that a computer has stopped or is stuck, and tell me only when I have to act?
- ## Answer
	- Each computer copies the counts and ages of its health record every 30 minutes to its own branch of my private dotfiles-history repository. My Omarchy desktop and my MacBook each read the other's record.
	- The reading computer finds a record that stopped coming, a stopped `fleet:watch`, a main manager that isn't running or listening, a prompt or message left waiting, memory under its floor or exhausted usage. It restarts a stopped `fleet:watch` itself, because the watched computer's own list allows that. Everything else goes to its own main manager, one line per problem with the command to run, and once more when the problem clears.
	- The class of mistake is a check that runs on the thing it checks, so it stops when that thing stops. The fix puts the check on another computer and keeps every repair on a written list.
- ## Where it lives
	- [codekiln/dotfiles#1327 · One supervisor on another host notices a stale or stuck host without codekiln](https://github.com/codekiln/dotfiles/issues/1327): the issue, and the dotfiles pull request that closes it, which adds `fleet:health-publish`, `fleet:supervise` and their timer.
	- [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]], section "How computers are supervised": what every manager in every harness reads about it.
- ## How it is checked
	- `test/fleet-supervision.sh` in my dotfiles runs two stand-in computers against a local copy of the repository: a healthy one, a stale one, a missing one, a stopped `fleet:watch` repaired with no message, a dead manager, a stuck prompt, exhausted usage, low memory, and a repair the watched computer refuses. The pre-commit hook runs it.
	- The end-to-end run from the MacBook, with nobody touching either computer, is still to come; its steps are in the change's design.
