logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- The agents-upkeep jobs, the reaper, `fleet:record`, `lsg:nudge`, `nvim:watchdog` and `agents:wake`, run on macOS as launchd agents with `StartCalendarInterval`, from the same one-line-per-job table that renders their systemd timers on Omarchy. On a wake, `after-resume` holds back every job but `agents:wake`, as it does after a resume on Omarchy. The class: a machine duty declared for one platform's scheduler only, so every other platform silently goes without it.
- ## Why
	- 2026-12-22: codekiln noticed that finished workers' windows weren't being closed on the work Mac. `launchctl list` showed none of the upkeep timers there.
- ## Where it lives
	- [dotfiles#1004 run the agents-upkeep jobs on macOS as launchd agents](https://github.com/codekiln/dotfiles/pull/1004), for [dotfiles#992](https://github.com/codekiln/dotfiles/issues/992).
	- [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]], whose macOS mechanism this implements.
- ## How it is checked
	- `test/upkeep-jobs.sh`, run by Lefthook, renders each job's systemd units and launchd agent and fails when their schedule, command or resume skip disagree with the table. `test/after-resume.sh` skips a launchd run at a wake and keeps one started by hand or long after it.
