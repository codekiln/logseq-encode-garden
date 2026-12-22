logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- An agent brings codekiln a pull request, command or decision only when codekiln can act on it the moment they look: a pull request merges cleanly, its checks pass and its title says what it changes. `tmux:hand-command` refuses to hand over a `gh pr merge` GitHub doesn't report mergeable and clean. The class: an agent spends codekiln's attention on an action that can't be taken yet.
- ## Why
	- On 2026-12-22 an agent handed codekiln a merge of [codekiln/dotfiles#907 30 broken tests pass again](https://github.com/codekiln/dotfiles/pull/907) while it conflicted with `main`. codekiln: "It goes against my needs to to have my attention directed at something that's not ready for it." The agent first saved the lesson in its own Claude Code memory; codekiln pointed it at [[My/Principle/Own-the-System-Around-the-Models]], so it lives here and in the dotfiles instead.
- ## Where it lives
	- [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]] states the rule.
	- [codekiln/dotfiles#1003 never hand codekiln a merge that can't merge](https://github.com/codekiln/dotfiles/pull/1003) adds the check to `tmux:hand-command` and points the `hand-codekiln-a-command` and `bring-codekiln-a-decision` skills at the rule.
- ## How it is checked
	- `test/tmux-hand-command-ready-merge.sh` in the dotfiles, run by the pre-commit hook, checks that a conflicting or blocked pull request is refused and a clean one handed over. Nothing checks mechanically that a pull request brought in chat or on a decision page is ready; the skills point at the rule.
