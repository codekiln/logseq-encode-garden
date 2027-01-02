logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2027-01-01 Fri]]
week:: 2026-W53

- ## Situation
	- When a model's usage limit runs out, Claude Code opens its own usage-limit menu, the one `/rate-limit-options` draws. Its choices are to stop and wait for the reset, to wait and continue automatically at the reset, or to spend a reset or usage credit. It ends in "enter to confirm · esc to cancel".
	- `tmux:check-prompts`, `tmux:reap-workers` and `fleet:watch` in my dotfiles read each agent pane's screen. A footer with "esc to cancel" meant a permission prompt that only I answer.
	- `tmux:dismiss` marks a finished worker's window so the reaper closes it. A manager names the window as `=session:window-name`.
- ## Complication
	- On the evening of 2027-01-01 I saw a worker in one of my sessions stopped at its model's weekly limit, which resets on Jan 5, with its message listener stopped. 14 older windows of that session sat in the usage-limit menu.
	- The menu's footer read as a permission prompt. So the tools reported 14 windows as waiting on me, and the reaper kept the dismissed ones open for good, as if each waited on my answer.
	- Two windows in that session shared a name, and a dismissal by that name reached the wrong window. tmux resolves a name two windows share to the first of them without a word.
- ## Question
	- How does the fleet tell a window stopped at a usage limit from one waiting on me, and make sure a dismissal reaches the window the manager meant?
- ## Answer
	- The usage-limit menu is its own state, `limit`, read in one place that every tool shares. `tmux:check-prompts` lists the window as "stopped at a usage limit", with the limit and its reset time, and doesn't count it as waiting on me. `fleet:watch` tells the main manager to leave the menu alone and hand the task on. Nothing presses the menu's keys, since one of its choices spends a reset, which is my call.
	- The reaper keeps an undismissed worker at the menu as `quota`. A dismissed one closes under the usual guards, as if its prompt were empty.
	- A window is known by tmux's window id, such as `@12`, which never changes while the window lives. `tmux:dismiss` refuses a name two windows share and lists each window's id. Its ledger records the id and the owner, the manager that started the window. The records that know a window only by name stay while another window shares the name.
	- The classes of mistake: a screen the harness drew for itself read as a question for me, and a window picked out by a name that isn't unique.
- ## Where it lives
	- [codekiln/dotfiles#1373 · a usage-limit menu is no longer reported as a prompt, and tmux:dismiss acts on the window id](https://github.com/codekiln/dotfiles/pull/1373): the `limit` state, the window-id checks, and the OpenSpec change `2027-01-01-limit-menus-and-window-ids`, for [codekiln/dotfiles#1323](https://github.com/codekiln/dotfiles/issues/1323).
	- The `tmux-ai-lazyvim` skill in my dotfiles: it tells managers in every harness to leave a usage-limit menu alone and to dismiss by id when names repeat.
- ## How it is checked
	- `test/agent-input-state.sh` in my dotfiles reads two menus captured from real panes, at 44 and 92 columns, as `limit`, and Claude Code's real approval prompts still as approvals.
	- `test/tmux-check-prompts.sh` and `test/fleet-watch.sh` check that a menu is reported apart from the prompts. `test/tmux-worker-lifecycle.sh` checks that an undismissed worker at the menu is kept, a dismissed one closes, a dismissed one at a real approval is kept, and a dismissal by a shared name is refused.
