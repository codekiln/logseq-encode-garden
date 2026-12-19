logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- Before an agent starts a `lsg` issue, `mise run work:claim` now counts an assignee and a branch named for the issue as a claim, beside the open or draft pull request it already counted. A branch counts only while it has an open pull request or its last commit is less than eight hours old, because a crash or a suspend leaves branches behind; an assignee holds the issue until someone removes it. The task posts no comment when it claims or releases an issue.
	- The `lsg` rule asks an agent to claim with a `ghi-<issue>-<short-name>` branch and an early draft pull request, and to write a comment only when it hands an issue to someone else.
- ## Why
	- I run `lsg` agents on more than one computer, and they must not start the same issue twice. The state GitHub already holds, a pull request, a branch or an assignee, is the claim; a comment adds noise, and the repository is public, so nothing about the computer an agent runs on belongs there.
- ## Where it lives
	- [logseq-gardener#1236 fix(work): claim without comments and honor assignees and issue branches](https://github.com/codekiln/logseq-gardener/pull/1236) changes the `work:claim` task and the `work-claims` rule, for [logseq-gardener#1235 Make work:claim honor assignees and issue branches, and post no comments](https://github.com/codekiln/logseq-gardener/issues/1235).
	- [logseq-gardener#1232 feat(work): claim an issue before working on it](https://github.com/codekiln/logseq-gardener/pull/1232) added the task and the rule earlier the same day.
- ## How it is checked
	- `mise run work:claim-test`, part of `mise run ci`, runs the task against a stand-in for `gh` and fails when a released claim's old label event lets a session take over a fresh `claim/<issue>` branch.
	- No check yet covers the assignee and issue-branch claims, or that agents leave no routine comment.
