logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-27 Sun]]
week:: 2026-W52

- ## Situation
	- `tmux:reap-workers` closes a finished worker's [[tmux]] window once nothing in it is in use. One of its checks reads the agent's input, so a message codekiln typed into the worker and never sent isn't lost when the window closes.
	- Workers run in [[Claude Code]] or [[Codex]], OpenAI's coding agent, and can also run in Cursor's or Copilot's CLI. Only Claude Code's input had a reader: the `detect-claude-code-autosuggestion` skill's script, which tells Claude Code's own dim suggestion from typed text.
- ## Complication
	- The reaper skipped every other harness with one line, `keep "$harness's prompt isn't read yet"`. On 2026-12-27 at about 06:33 CT a dry run kept three finished Codex workers, though each worktree was clean, Codex's final report was on screen, and its input showed only the placeholder *Ask Codex to do anything*. codekiln had to close them by hand.
	- The shared busy check, which `tmux:restart`, `lsg:nudge` and the reaper rely on, read "esc to interrupt" in the last four lines only. Codex can draw it above its input, and a session with no client attached draws each agent pane 40 columns wide, where Claude Code cuts its footer to "esc to …". dotfiles-manager saw it on 2026-12-27 at about 08:10 ET: a manager mid-turn read as idle, and `lsg:nudge --dry-run` would have messaged it.
- ## Question
	- How can the reaper tell, for any harness, whether an agent's input holds nothing or a draft, without guessing and without losing a draft?
- ## Answer
	- Every agent pane's input now reads as one word of a shared contract: `empty`, `suggested`, `draft`, `menu`, `approval`, `busy` or `unknown`. Only `empty` and `suggested` let a window close. Busy and approval read the same way for every harness, then one adapter per harness reads the rest. A harness with no adapter reads `unknown`, which keeps the window.
	- Claude Code's adapter is the skill's script, unchanged. The new Codex adapter was built from screens captured from a real Codex 0.180.0 pane: the placeholder is drawn dim, even under `NO_COLOR`, and the hint "? for shortcuts" shows under the input only while it is empty. Both signs must agree before the input reads empty; the cursor can't decide, since it sits at the input's start on a draft too.
	- Busy is read from signs that survive a narrow pane: any cut start of "esc to interrupt", Claude Code's spinner line, and Codex's working line. While Claude Code streams text no spinner is on screen, so `tmux:restart` and `lsg:nudge` also read whether Claude's transcript has a turn open, which no width can hide.
	- `tmux:check-prompts` reports the contract's approval reading, so both tasks decide approvals the same way. Cursor and Copilot stay `unknown` until each has an adapter built from captured screens.
	- The class: a check that reads one harness and silently skips the rest. The fix is one contract with an adapter per harness, each from real captured screens, and a conservative default for a harness without one.
- ## Where it lives
	- [dotfiles#1104 read every harness's input state; reap done, idle Codex workers](https://github.com/codekiln/dotfiles/pull/1104), for [dotfiles#1103 tmux:reap-workers keeps every finished Codex worker](https://github.com/codekiln/dotfiles/issues/1103): the contract and the Codex adapter in `tmux/_agent-panes.sh`, the reaper and `tmux:check-prompts` changes, and the OpenSpec capability `agent-input-state`.
- ## How it is checked
	- `test/agent-input-state.sh`, run by Lefthook, reads each captured Codex screen in `test/fixtures/agent-input/codex/` and fails unless it reads as the state its file name starts with. It also checks that every harness's approval footer reads `approval` and that idle Cursor and Copilot read `unknown`.
	- The same test reads Claude Code screens captured from a real 40-column pane, busy ones as busy and idle ones as not, and real transcript turns, including one cut short with Esc. `test/fleet-restore.sh` and `test/lsg-nudge.sh` check that a restart waits on, and a nudge skips, an agent whose transcript has a turn open.
	- `test/tmux-reap-workers.sh` draws the captured Codex screens, with their cursor, in a private tmux server: it closes a done Codex worker at its placeholder, and keeps one holding a draft and a Cursor worker.
