logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-30 Wed]]
week:: 2026-W53

- ## Situation
	- My agents all run inside one [[tmux]] server per computer. The day's update installs new tools, including tmux, but a tmux server keeps running the binary it started from until it stops. `fleet:restore` in my dotfiles rebuilds the agent windows after a crash, from a record of every window.
- ## Complication
	- On 2026-12-30, killing a session from tmux's session tree crashed my Mac's tmux server and every agent with it. The bug was one tmux 3.8a fixed, and 3.8a was installed, but the server had started on 2026-12-25 from the 3.8 binary. Earlier issues were closed because the installed version looked right; nothing compared it with the version the running server reports.
	- After the crash, the restore's preview would have brought back the session whose kill caused the crash, a worker that never got past its first prompt, and workers that had finished, and a manager could only read the preview and choose by hand.
- ## Question
	- How does a manager learn that the running tmux server is older than the installed tmux, and how does a restore bring back only the work that should come back?
- ## Answer
	- `tmux:check-version` compares the server's own version with the tmux the shell runs now, and on Linux also notices a server whose binary was replaced. When they differ it prints one warning with the steps of the planned restart. It only reads; the stop stays mine. `tmux:check-managers`, which every tend run reports to the manager, carries the warning, and the `tend-dotfiles` skill tells the manager to put the restart steps in front of me once.
	- `fleet:restore` now leaves out, with a reason for each, a session recorded twice, a session that never wrote a transcript, a worker whose issue is closed, and a worker that stopped changing a day before the crash. It takes windows to exclude or include, or an edited plan file, and writes its plan with every session id so nothing it leaves out is lost.
	- The class of mistake: trusting what is installed as what is running, and a recovery tool that rebuilds everything because a program can't tell which work is over.
- ## Where it lives
	- [codekiln/dotfiles#1257 · warn of a stale tmux server and restore selectively](https://github.com/codekiln/dotfiles/pull/1257): the new task, the restore's selection, and the `tend-dotfiles` skill's line, for [codekiln/dotfiles#1245](https://github.com/codekiln/dotfiles/issues/1245).
- ## How it is checked
	- `test/tmux-check-version.sh` in my dotfiles runs the check against a stub tmux: an old server with a new tmux, no server, the same version, and a server on another protocol, and checks that `tmux:check-managers` reports it. `test/fleet-restore-select.sh` runs the restore on a synthetic fleet with each case the issue lists. Both run in the pre-commit hooks.
