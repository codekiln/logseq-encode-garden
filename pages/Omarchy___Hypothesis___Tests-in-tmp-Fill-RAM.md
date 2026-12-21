logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: supported
since:: [[2026-12-20 Sun]]
fix:: [codekiln/dotfiles PR 746 · pin mise's folders in every test that moves XDG data or cache](https://github.com/codekiln/dotfiles/pull/746), [codekiln/dotfiles PR 741 · keep running Claude sessions' /tmp files](https://github.com/codekiln/dotfiles/pull/741)

- # Claim
	- `/tmp` is RAM. A test or sandbox that points `XDG_DATA_HOME` or `XDG_CACHE_HOME` into `/tmp` makes mise install every tool again into memory, and Claude Code scratch folders there pile up, so `/tmp` alone can hold several GB.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 746 · pin mise's folders in every test that moves XDG data or cache](https://github.com/codekiln/dotfiles/pull/746): merged. Tests that move XDG folders keep mise's folders on disk.
	- [codekiln/dotfiles PR 741 · keep running Claude sessions' /tmp files](https://github.com/codekiln/dotfiles/pull/741): merged. Clears old Claude Code `/tmp` files and keeps running sessions' files.
	- Worker briefs put sandboxes under `~/.cache`, never `/tmp`.
- # Prediction
	- ## If right
		- `/tmp` holds under 2 GB in every capture and in the day's highest sample.
	- ## If wrong
		- A capture finds `/tmp` over 2 GB, or a scope's growth matches files written under `/tmp`.
- # Deciding evidence
	- The capture's `/tmp` usage and its largest folders; the day's highest `/tmp` sample.
- # History
	- [[2026-12-19 Sat]]: [[Omarchy/Incident/26/12/systemd-oomd-Killed-tmux-and-the-Restart-Changed-Its-Theme]]. A pre-commit test installed 5.6 GB of tools into `/tmp`; Claude scratch held 6.7 GB more. Supported.
	- [[2026-12-20 Sun]]: [[Omarchy/Incident/26/12/systemd-oomd-Killed-Idle-Managers-Before-the-Growing-Worker]]. The worker that reached 17.1 GB was running a headless Neovim with a fresh profile under `/tmp`. Supported.
	- [[Omarchy/Log/26/12/21-Mon]]: `/tmp` was not measured. Not tested.
