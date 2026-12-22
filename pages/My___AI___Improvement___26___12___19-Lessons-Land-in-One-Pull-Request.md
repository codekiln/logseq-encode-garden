logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- A lesson's log page lands with the lesson: in the same garden pull request, or in a garden pull request opened beside a dotfiles one and merged with it. The lesson's OpenSpec change is synced and archived in the pull request that implements it, not in a second one.
	- Each `tend-dotfiles` pass runs `find-unlogged.sh` and lists, in its summary and history entry, each merged agent-configuration pull request that no log page links.
- ## Why
	- The audit [[My/AI/Agent/Fleet/Explanation/Where-the-Tmux-Standard-and-the-Learning-Loop-Live]] found that a lesson on [[2026-12-18 Fri]] took four to six pull requests across this garden and the dotfiles, that about fifteen of that day's lessons had no log page, and that nothing ran `find-unlogged.sh` until the weekly review.
- ## Where it lives
	- [dotfiles#736 Land a lesson's log page and OpenSpec archive with its change; tend lists unlogged ones](https://github.com/codekiln/dotfiles/pull/736) changes the `log-agent-improvement`, `resolve-dotfiles-issue-with-worker` and `tend-dotfiles` skills, for [dotfiles#729 Close the learning loop](https://github.com/codekiln/dotfiles/issues/729).
	- [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]] steps 4 and 6 give the same timing for every change to a garden or the dotfiles.
	- [logseq-encode-garden#805 land a lesson's log page and OpenSpec archive with its change](https://github.com/codekiln/logseq-encode-garden/pull/805) changes steps 4 and 6 of [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]] and adds this page.
- ## How it is checked
	- `test/learning-loop.sh` in the dotfiles, a pre-commit job, fails when `tend-dotfiles` stops running `find-unlogged.sh`, or when a skill, global rule or spec sends an OpenSpec archive to a second pull request.
	- No check yet shows that agents put the log page in the same pull request; a page that misses it shows up in the next tend pass's `find-unlogged.sh` list.
