logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- An agent designing a Logseq Desktop feature for `lsg` looks up the kind of feature in a table and builds what it says: a shortcut becomes Vim's own key or a `<localleader>` key with a which-key name, a menu becomes a picker, the sidebar becomes a split or the quickfix list, an operating-system integration follows the plugin LazyVim users already use. When no row fits, the agent adds one in the feature's pull request.
- ## Why
	- [[2026-12-20 Sun]]: "i want to know how my agents can converge on features like this without me having to specify every last little translation of a native logseq applciation feature into how it manifests in a way that's considered idiomatic for someone like Dusty Phillips (a person that knows a lot about LazyVim)."
	- [[lsg/Q/How-can-my-agents-turn-a-Logseq-feature-into-idiomatic-LazyVim-without-me-specifying-each-detail]] found that `lsg`'s goals said to follow LazyVim's conventions but not how each kind of Logseq feature translates.
- ## Where it lives
	- [logseq-gardener#1303 add a rule for turning a Logseq feature into idiomatic LazyVim](https://github.com/codekiln/logseq-gardener/pull/1303) adds `.rulesync/rules/logseq-to-lazyvim.md` and links it from the goals and Logseq parity rules, for [logseq-gardener#1301 Add a rule for turning a Logseq feature into idiomatic LazyVim](https://github.com/codekiln/logseq-gardener/issues/1301).
- ## How it is checked
	- There is no mechanical check yet. The first feature built under the rule, [logseq-gardener#1298 Paste an image from the clipboard into assets/ with a link, as Logseq does](https://github.com/codekiln/logseq-gardener/issues/1298), shows whether an agent follows it unprompted.
