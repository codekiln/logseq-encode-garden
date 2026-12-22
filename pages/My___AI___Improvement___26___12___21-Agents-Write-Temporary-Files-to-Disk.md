logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- Where `/tmp` is RAM, every agent the launcher starts, in any harness, writes its temporary files to a folder of its own under `~/.cache/agent-tmp/`, and the reaper removes the folder with the agent's window. The class: a test's files filling RAM because the agent was only asked, in its brief, to keep them out of `/tmp`.
- ## Why
	- Two of the three out-of-memory incidents of 2026-12-19 to 21 began with a test writing to `/tmp`, which is RAM on Omarchy. [[Omarchy/Plan/Memory-Stable-Agent-and-Editor-Setup]] asks for a test's files to go to disk by default.
- ## Where it lives
	- [codekiln/dotfiles#951 tmux:ai-lazyvim: give each agent a temporary folder on disk](https://github.com/codekiln/dotfiles/pull/951) changes `tmux:ai-lazyvim` and `tmux:reap-workers`, for [codekiln/dotfiles#944](https://github.com/codekiln/dotfiles/issues/944). Its design records what was measured and tested, including why the agent's message registry stays shared.
- ## How it is checked
	- `test/tmux-ai-lazyvim-agent-tmpdir.sh` and `test/tmux-reap-workers.sh` in the dotfiles run from the pre-commit hook. A launcher-started agent in a real systemd scope wrote 200 MB through `mktemp`, and its scope's `shmem` stayed at 0.
