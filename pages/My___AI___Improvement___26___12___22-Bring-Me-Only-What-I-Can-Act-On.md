logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- In every repository, an agent asks for codekiln's review, decision or go on a pull request only when its CI is green, every discussion thread is resolved, it has no merge conflict and it meets the repository's conventions. `check-pr-ready` checks all four and prints what is missing, and `tmux:hand-command` refuses a merge it doesn't pass. The class: an agent spends codekiln's attention on something that can't be acted on yet.
- ## Why
	- On 2026-12-22 an agent handed codekiln a merge of [codekiln/dotfiles#907 30 broken tests pass again](https://github.com/codekiln/dotfiles/pull/907) while it conflicted with `main`. codekiln: "It goes against my needs to to have my attention directed at something that's not ready for it." Later that day the same pull request reached codekiln with an unresolved review thread, and they widened the rule: "across all my repos, by default, don't ask for my review until the ci is green, all discussion threads have been addressed, and the repo's PR conventions have been met." The agent first saved the lesson in its own Claude Code memory; codekiln pointed it at [[My/Principle/Own-the-System-Around-the-Models]], so it lives here and in the dotfiles instead.
- ## Where it lives
	- [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]] states the rule.
	- [codekiln/dotfiles#1003 check-pr-ready before naming a pull request to codekiln](https://github.com/codekiln/dotfiles/pull/1003) adds `check-pr-ready` beside `check-pr-title`, has `tmux:hand-command` run it, and tells every agent to run it through the global rule and the `hand-codekiln-a-command` and `bring-codekiln-a-decision` skills.
- ## How it is checked
	- `test/tmux-hand-command-ready-merge.sh` in the dotfiles, run by the pre-commit hook, checks that a merge `check-pr-ready` fails is refused, and `test/check-pr-ready.sh` feeds `check-pr-ready` a stub GitHub with each missing condition. Nothing checks mechanically that a pull request named in chat or on a decision page passed it; the global rule and the skills tell agents to run it.
