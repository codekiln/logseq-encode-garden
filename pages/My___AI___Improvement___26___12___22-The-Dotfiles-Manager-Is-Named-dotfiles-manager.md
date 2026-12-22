logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- The manager of the `dotfiles` tmux session is named `dotfiles-manager`, not `dot-manager`. Agents send dotfiles work to `dotfiles-manager`, and the dotfiles specs, tests and fixtures use that name. Pages that record history keep the old name.
- ## Why
	- On 2026-12-22 I said: "can you persistently rename "dot-manager" to "dotfiles-manager" to dispel ambiguity about whether it has to do with ChatGPT Dot".
	- A name an agent reads should say what it manages; `dot` could be read as another product.
- ## Where it lives
	- [dotfiles#1047, rename dot-manager to dotfiles-manager (#1044)](https://github.com/codekiln/dotfiles/pull/1047): renames the name in current specs and tests, and its OpenSpec design holds the steps that rename the running manager.
	- [My/AI/Rule/Managers-Hand-Work-to-Workers](logseq://graph/logseq-encode-garden?page=My/AI/Rule/Managers-Hand-Work-to-Workers): the rule that sends dotfiles work to the manager by name.
	- [Logseq/Entity/Decision/Human](logseq://graph/logseq-encode-garden?page=Logseq/Entity/Decision/Human): its `asked-by::` example names the manager.
- ## How it is checked
	- `test/tmux-switch-harness.sh` and the other manager tests in the dotfiles run with the new name. Nothing checks that a page avoids the old name.
