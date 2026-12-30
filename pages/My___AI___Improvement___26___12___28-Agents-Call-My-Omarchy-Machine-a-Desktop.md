logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-28 Mon]]
week:: 2026-W53

- ## Situation
	- My dotfiles hold comments, test notes and OpenSpec scenario names that explain why each setting is the way it is. Agents read them when they work in the repository, and copy their words into new pages and briefs. My Omarchy computer is a desktop.
- ## Complication
	- 33 live files in the dotfiles called that machine "the laptop", in comments for systemd units and mise tasks, in test comments and in scenario names. An agent copied the word into a Decision page that said "two OOM kills on this Omarchy laptop".
	- On 2026-12-28 I said: "I don't have an omarchy laptop yet. I have an omarchy desktop. this is an example of needless specificity".
- ## Question
	- How do agents stop writing a false machine type that they learned from the repository?
- ## Answer
	- The live files now say "computer", or "desktop" where the kind of machine matters, and the machine is left out where naming it adds nothing. Archived OpenSpec changes stay as written, because they are history.
	- The class of mistake is a wrong or needless detail in the files agents read, which agents repeat in everything they write. The laptop is the example. Fixing the source removes what agents copy.
- ## Where it lives
	- [codekiln/dotfiles#1166 · call the Omarchy machine a desktop](https://github.com/codekiln/dotfiles/pull/1166): the wording change in the live files and one renamed OpenSpec requirement header.
	- [codekiln/dotfiles#1165 · Omarchy machine is a desktop, not a laptop](https://github.com/codekiln/dotfiles/issues/1165): the issue with my words and the list of files.
- ## How it is checked
	- There is no mechanical check yet. Nothing fails when a new comment calls the machine a laptop again.
