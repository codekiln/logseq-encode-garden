logseq-entity:: [[Logseq/Entity/Software/Project]]

- # check-pr-ready
	- A command in codekiln's [[chezmoi]] dotfiles, installed as `~/.local/bin/check-pr-ready`, that says whether a pull request is ready to bring to codekiln: its checks, conversation, mergeability and title conventions. It exits 0 only when all pass, and otherwise prints a to-do list.
	- Specified in [openspec/specs/pr-ready-check](https://github.com/codekiln/dotfiles/blob/main/openspec/specs/pr-ready-check/spec.md); the rule it enforces is [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]].
	- When a repository has no CI, it runs the command the repository names under `command_when_no_ci`; in the dotfiles that command runs the [[lefthook]] pre-commit hooks over every file.
	- `check-pr-bar`, installed beside it, decides whether a pull request needs codekiln's decision: it does when it deletes or changes a test case in `test/check-pr-ready.sh` or removes a requirement from `.github/pr-ready.json`. [[check-pr-ready/Explanation/How-a-Pull-Request-Reaches-codekiln]] draws the whole process.
