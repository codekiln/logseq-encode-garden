logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- When incoming changes collide with my uncommitted or untracked work in my own checkout, such as a fast-forward of `main` after an agent's pull request merges, the agent merges the two in place with `git merge-file`, keeps every line of mine, leaves the result uncommitted and reports in one line. It no longer moves my file to `~/.local/state/agent-set-aside/` or asks me to copy my edits back.
- ## Why
	- [[2026-12-20 Sun]], after an agent set aside my uncommitted `journals/2026_12_20.md` and told me to copy my edits back: "What do you mean set aside? My work should never be set aside. Why are you giving me instructions to copy them back into today's journal? It's your job to resolve these kinds of conflicts."
	- The set-aside rule came from [dotfiles#473 Merge an agent's saved change into unsaved edits](https://github.com/codekiln/dotfiles/pull/473), which added it to stop agents deleting such a file; it kept the bytes but handed me the merge.
- ## Where it lives
	- [[My/AI/Rule/Merge-Into-My-Uncommitted-Work-Never-Set-It-Aside]] states the rule and how to merge; step 7 of [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]] now points to it.
	- [dotfiles#810 Merge into codekiln's uncommitted work instead of setting it aside](https://github.com/codekiln/dotfiles/pull/810) replaces the section of my global startup rule with one quoting the rule page, so [[Claude Code]], [[Codex/CLI]] and [[GitHub/CoPilot/CLI]] carry it, for [dotfiles#809](https://github.com/codekiln/dotfiles/issues/809).
	- [logseq-encode-garden#858 Merge into codekiln's uncommitted work instead of setting it aside](https://github.com/codekiln/logseq-encode-garden/pull/858) adds the rule, step 7's merge and this page.
- ## How it is checked
	- `test/merge-into-open-nvim-buffer-eval.sh` in the dotfiles scores the `ff-untracked` scenario on `notes.md` holding my saved line and the incoming change, uncommitted, with nothing set aside, and fails when a scripted agent that deletes the file passes.
	- The dotfiles' `overview-garden-sections` pre-commit check fails when the startup rule's section differs from the rule page's first bullet.
