logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-28 Mon]]
week:: 2026-W53

- ## Situation
	- Agents I start in tmux work as workers, each in its own tmux window. `tmux:reap-workers`, a mise task in my dotfiles that runs every 15 minutes, closes a worker's window once its work looks finished: its GitHub issue closed, its pull request merged, its worktree gone, its conversation idle, and its prompt empty or showing only Claude Code's own suggestion.
	- A worker that needs my go or my decision asks in its own pane, per [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]], through the `bring-codekiln-a-decision` or `prefill-a-command` skill.
- ## Complication
	- On 2026-12-28 at 15:06 the reaper closed the worker for dotfiles issue 1132 with "pull request …/1147 merged, idle 11 min, prompt suggested", while that worker was still waiting for my go in its own pane to run a repair. Its pull request had closed the issue on merge, so every signal the reaper reads said "finished". The one fact that said otherwise lived only in the worker, which had no way to tell the reaper.
- ## Question
	- How does a worker that waits on me keep its window until I answer, whatever its issue and pull requests say?
- ## Answer
	- Before a worker asks me for a go or a decision, it runs `mise run tmux:wait-on "<what>"`, which marks its own tmux window as waiting on me, and it runs `mise run tmux:wait-on --clear` once it has acted on my answer. The reaper keeps any window so marked and says what it waits on and since when.
	- Justified because only the worker knows it waits; inferring a wait from the screen would miss some and keep finished windows forever. The class of mistake: a cleanup that infers "finished" from outside signals, with no way for the agent to say it is still waiting on a human. The fix covers every wait on me through the two skills every such wait goes through, not only a repair go.
- ## Where it lives
	- [codekiln/dotfiles#1162 tmux:reap-workers keeps a worker waiting on codekiln](https://github.com/codekiln/dotfiles/pull/1162) adds the `tmux:wait-on` task, the reaper's keep, and one sentence each in the `bring-codekiln-a-decision` and `prefill-a-command` skills; [codekiln/dotfiles#1160](https://github.com/codekiln/dotfiles/issues/1160) is its issue.
	- The dotfiles spec `openspec/specs/tmux-reap-workers` holds the requirements.
- ## How it is checked
	- `test/tmux-reap-workers.sh` in the dotfiles sets and clears the mark with `tmux:wait-on` in a sandboxed tmux server, and keeps a window whose issue closed, pull request merged and prompt shows a suggestion, because it waits on me. The same scenario fails against the reaper before this change. Whether a worker runs `tmux:wait-on` when it asks rests on the skills; there is no mechanical check of that yet.
