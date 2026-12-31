logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- Managing agents start workers in tmux windows with `tmux:ai-lazyvim`. When a manager accepts a worker's final report, it runs `tmux:dismiss`, and `tmux:reap-workers`, run every 15 minutes by a timer, closes the window once the agent has been quiet for 10 minutes, under guards that keep anything still in use.
- ## Complication
	- On 2026-12-31 the PowerSpec ran out of memory: systemd-oomd ended a process at 17:49 with 31 windows open in one session. The manager dismissed 15 finished workers at 17:55, but the 18:05 reaper run kept them, because their transcripts had changed 6 to 8 minutes earlier, and the next run was 18:20. A guarded reap by hand at 18:08 closed 11 windows and raised available memory from 3.4 to 7.9 GiB. Nothing recorded what the manager had accepted, and `tmux:ai-lazyvim` started new agents whatever memory was left.
	- codekiln asked for "an immediate unblock followed by a harness-independent process fix", on [codekiln/dotfiles#1320](https://github.com/codekiln/dotfiles/issues/1320).
- ## Question
	- How does a finished worker's memory come back within minutes of its manager accepting its report, and how does a manager avoid starting a worker the machine has no room for?
- ## Answer
	- A manager dismisses a worker in the same turn it accepts the report, with the result it accepted, the pull requests and any follow-up it still owns; `tmux:dismiss` refuses a dismissal with no result and writes the three to a ledger file and the work log. It then starts one guarded reap of that window 4 minutes later, and a dismissed agent needs 3 quiet minutes instead of 10. Every guard still holds: typed text, an approval prompt, unsaved Neovim buffers, a waiting mark, a parked usage limit and work handed to the worker after it was done each keep the window.
	- `tmux:reap-workers --states` lists every agent window's state for a manager's check-in, so a finished worker nobody dismissed shows up.
	- `tmux:ai-lazyvim` measures available memory before it starts an agent, closes finished workers once if memory is short, and refuses with exit 5 when one more agent would still fall under the floor in `budgets.tsv`. Only codekiln overrides it, with a reason the work log keeps.
	- The class of mistake: finished work keeps holding memory while new work starts. The 17:49 kill is the example.
- ## Where it lives
	- [codekiln/dotfiles#1326 · Close dismissed workers within minutes, and refuse a new agent when memory is under its floor](https://github.com/codekiln/dotfiles/pull/1326) changes `tmux:dismiss`, `tmux:reap-workers`, `tmux:ai-lazyvim` and the `tmux-ai-lazyvim` and `resolve-dotfiles-issue-with-worker` skills that tell managers how to dismiss.
	- [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] names the 3-minute close and the memory check under its section on closing finished workers.
- ## How it is checked
	- `test/tmux-worker-lifecycle.sh` in the dotfiles runs dismissed Claude, Codex, Cursor and Copilot workers on a scratch tmux server, with a pane at an approval prompt, typed text, a parked usage limit and a follow-up after done, and checks the ledger, the scheduled reap and `--states`. `test/tmux-ai-lazyvim-capacity.sh` checks readings below, at and above the floor. Both run from the dotfiles' pre-commit hooks.
