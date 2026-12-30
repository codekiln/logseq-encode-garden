logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-29 Tue]]
week:: 2026-W53

- ## Situation
	- Each area of my work has a [[tmux/session]] on my Omarchy desktop, with its managing agent in window 0. The rules in this garden told agents which session holds the main manager, and named it `gardens`, run by "the gardens manager".
- ## Complication
	- On 2026-12-29 encode-manager renamed my `encode` session to `gardens`, because [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] said the main manager lives there.
	- I said that day: "I don't want a 'gardens' session. I want an `encode` session for my encode garden, an ls-garden session for my logseq-garden, a `logseq-gardener` session for that repo, and a `dotfiles` session for that repo." The dotfiles manager is `dotfiles-manager` on every computer.
- ## Question
	- Where does an agent learn a session's name, so that a stale rule can't make it rename one of my sessions?
- ## Answer
	- Each computer's session names, and the manager of each, are declared on its page `My/Computer/<machine>/Fleet/Inventory` in logseq-garden. Agents read them there, and never choose a session name or rename a session themselves.
	- The rules name the current sessions: `encode` and encode-manager for this garden, `ls-garden` for logseq-garden, `logseq-gardener`, and `dotfiles` with `dotfiles-manager`. Dated examples and quotes keep the names they had then.
	- The class of mistake: a rule restated a fact about one machine's setup, and an agent changed the machine to match the rule. The fix keeps the fact on one page per machine and has rules point there.
- ## Where it lives
	- [codekiln/logseq-encode-garden#1083 · rules use codekiln's current tmux session names](https://github.com/codekiln/logseq-encode-garden/pull/1083): updates the rules below and adds this page.
	- [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]]: names encode-manager in `encode` and says where the session names are declared.
	- [[My/AI/Rule/Tmux/Keep-Sessions-and-Windows-in-Priority-Order]]: the main session on Omarchy is `encode`.
	- [[My/AI/Rule/Managers-Hand-Work-to-Workers]]: a garden question goes to encode-manager.
	- [[My/AI/Agent/Fleet]]: its example session names.
	- The setting `main_session` in my dotfiles changes in a dotfiles pull request by dotfiles-manager, and garden-manager writes the inventory pages in logseq-garden.
- ## How it is checked
	- No mechanical check yet. Nothing fails a page that names a session the inventory doesn't declare.
