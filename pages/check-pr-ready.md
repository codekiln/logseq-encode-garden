logseq-entity:: [[Logseq/Entity/Software/Project]]

- # check-pr-ready
	- A command in codekiln's [[chezmoi]] dotfiles, installed as `~/.local/bin/check-pr-ready`, that says whether a pull request is ready to bring to codekiln: its checks, conversation, mergeability and title conventions. It exits 0 only when all pass, and otherwise prints a to-do list.
	- Specified in [openspec/specs/pr-ready-check](https://github.com/codekiln/dotfiles/blob/main/openspec/specs/pr-ready-check/spec.md); the rule it enforces is [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]].
	- Its local gate runs [[lefthook]] over every file when a repository has no CI.
