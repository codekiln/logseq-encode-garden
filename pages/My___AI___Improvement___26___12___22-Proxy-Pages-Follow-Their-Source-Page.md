logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- A page in one garden that stands in for or translates a page in another records the source commit it reflects, in `proxy-source-commit:`. Tasks list the pages behind their source and write that commit, an agent with the `tend-garden-proxies` checklist does the translation, and a weekday check messages the garden's managing agent when a page falls behind. The class: one piece of knowledge kept in two gardens with nothing that says when the copies have parted.
- ## Why
	- On [[2026-12-22 Tue]], after the Human Decision definition got one home here: "have Fable design a way that this garden can periodically be tended, so that any items that descend from or proxy the items in the encode garden can receive updates. This could involve creating a version number for entity definitions. [...] my goal here is to acknowledge my principle of don't repeat yourself, or DRY, when it comes to general purpose entity definitions. But I don't want to do that at the expense of needing to specify 1,000 translation layers manually."
	- The fix follows [[My/Principle/Simplify/Don't Repeat Yourself DRY]] and [[My/Principle/Own-the-System-Around-the-Models]]: global mise tasks and a global skill, so every harness on every machine tends the same way.
- ## Where it lives
	- [codekiln/dotfiles#988 proxy pages follow their source page](https://github.com/codekiln/dotfiles/pull/988), for [codekiln/dotfiles#987 tend garden pages that proxy a page in another garden](https://github.com/codekiln/dotfiles/issues/987): the tasks `garden:proxies:behind`, `garden:proxies:pin` and `garden:proxies:tend`, the skill `tend-garden-proxies`, the weekday LaunchAgent and the spec `garden-proxy-tend`.
	- [[Knowledge/Proxy/Discussion]] gives the decisions and what was weighed against each.
	- [[Logseq/Entity/Proxy/Page]] points proxies in another format at that page.
- ## How it is checked
	- `test/garden-proxies.sh` in the dotfiles, run by Lefthook, checks each state the list reports, both forms of the pin, and that the weekday check sends one message per change. Nothing checks mechanically that an agent's translation says what the source says; the checklist and the pull request are the check.
