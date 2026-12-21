logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- `tmux:reap-workers` keeps a worker's window while any pull request the worker opened or named is open: one of its window's branch, one of a worktree its work log names, or one whose URL its work log holds. The keep reason names each open pull request.
	- The line the reaper writes in a worker's work log lists only the steps it carried out.
- ## Why
	- [[2026-12-20 Sun]], 08:50: the reaper closed `logseq-gardener:ghi-1295-normal-mode-tab-indent` because [logseq-gardener PR 1299](https://github.com/codekiln/logseq-gardener/pull/1299) had merged. The same worker still owned [logseq-gardener PR 1316 · select, copy and act on the link under the cursor](https://github.com/codekiln/logseq-gardener/pull/1316) and [logseq-gardener PR 1321 · sync and archive indent-block-in-normal-mode](https://github.com/codekiln/logseq-gardener/pull/1321), both open and both in its work log. gardener-manager reported it for me in [dotfiles#828 tmux:reap-workers closed a worker that still had open pull requests](https://github.com/codekiln/dotfiles/issues/828), and dot-manager stopped the reaper's timer until the fix.
- ## Where it lives
	- [dotfiles#830 tmux:reap-workers: keep a worker while any of its pull requests is open](https://github.com/codekiln/dotfiles/pull/830) changes `tmux:reap-workers` and its OpenSpec spec `tmux-reap-workers`.
	- [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] now says a finished worker's window closes once every pull request it opened has merged or closed.
	- [logseq-encode-garden#874 Log the reaper keeping workers with an open pull request](https://github.com/codekiln/logseq-encode-garden/pull/874) updates the closing condition on [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] and adds this page.
- ## How it is checked
	- `test/tmux-reap-workers.sh` in the dotfiles, run by lefthook, keeps a worker whose own pull request merged while another branch's pull request is open, keeps one whose work log names an open pull request, and checks that a failed worktree removal logs no removal.
