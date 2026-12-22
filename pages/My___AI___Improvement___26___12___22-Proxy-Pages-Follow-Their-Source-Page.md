logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- A page in one garden that follows a page another garden owns records the source commit it reflects and the address of the guide for catching it up. Two tasks that travel with the [[Logseq/Entity/Proxy/Downstream]] definition list the pages behind their source and write that commit, an agent reads the diff and translates it with a checklist, and on my machines a weekday check messages the garden's managing agent when a page falls behind. The class: one piece of knowledge kept in two gardens with nothing that says when the copies have parted.
- ## Why
	- On [[2026-12-22 Tue]], after the Human Decision definition got one home here: "have Fable design a way that this garden can periodically be tended, so that any items that descend from or proxy the items in the encode garden can receive updates. This could involve creating a version number for entity definitions. [...] my goal here is to acknowledge my principle of don't repeat yourself, or DRY, when it comes to general purpose entity definitions. But I don't want to do that at the expense of needing to specify 1,000 translation layers manually."
	- Later the same morning: "Is there any way that this can not be a specific relationship between the encode garden and [my work garden], but a general purpose rule about the relationship between entities in different gardens, and how to propagate updates? if any of my colleagues have 2 knowledge gardens, I want to be able to direct them at a single method of having one of them that's in charge of an entity. And it should be kind of self-disclosive, you know, like my downstream entity should have with it a way to get its updates from the upstream entity."
	- The fix follows [[My/Principle/Simplify/Don't Repeat Yourself DRY]] and [[My/Principle/Own-the-System-Around-the-Models]]: the method lives in public pages and tasks that any garden, harness or person can use.
- ## Where it lives
	- [[Logseq/Entity/Proxy/Downstream]] defines the page and its four properties, and names its two tasks, [[Logseq/Entity/Proxy/Downstream/mise/Task/behind]] and [[Logseq/Entity/Proxy/Downstream/mise/Task/pin]].
	- [[Logseq/Entity/Proxy/Downstream/How-To/Follow-a-Page-From-Another-Garden]] is the page to hand to a colleague or their AI agent.
	- [[Logseq/Entity/Proxy/Downstream/Discussion]] gives the decisions and what was weighed against each.
	- [codekiln/dotfiles#988 proxy pages follow their source page](https://github.com/codekiln/dotfiles/pull/988), for [codekiln/dotfiles#987 tend garden pages that proxy a page in another garden](https://github.com/codekiln/dotfiles/issues/987): the weekday check `garden:proxies:tend` with its LaunchAgent, and the skill `tend-garden-proxies`, which points my agents at the how-to.
- ## How it is checked
	- `mise run logseq:entity:proxy:downstream:test` in this garden checks each state the list reports, both property forms, both forms of the pin, and a machine without ghq. `test/garden-proxies.sh` in the dotfiles, run by Lefthook, checks that the weekday check sends one message per change. Nothing checks mechanically that a translation says what the source says; the checklist and the pull request are the check.
