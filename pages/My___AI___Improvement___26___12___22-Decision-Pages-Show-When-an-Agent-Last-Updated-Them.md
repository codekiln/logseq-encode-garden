logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- Every Human Decision page carries `datetime-last-updated-by-ai::` right after `status::`, set by the agent on each write to the page from `date "+%Y-%m-%d %H:%M %Z"`, so I see how old the agent's part of the page is without opening its history. The class: a page an agent keeps for me that doesn't say how fresh it is, so I can't tell a current recommendation from a stale one at a glance.
- ## Why
	- On 2026-12-22, before 08:46, when an agent stamped the first page: "please add something to this specific decision record and to decision records in general that list datetime-last-updated-by-ai as an attribute, which should use the datetime in the timezone of the computer. why: i don't know how fresh that is at a glance."
	- The time comes from the agent's computer and is never estimated, since an agent's guess at the clock is often hours off.
- ## Where it lives
	- [codekiln/logseq-encode-garden#973 Show when an agent last updated a decision page](https://github.com/codekiln/logseq-encode-garden/pull/973) adds the property to [[Logseq/Entity/Decision/Human]], adds the check and its commit-msg hook, and stamps the open Decision pages with the time of their last agent commit.
	- [codekiln/dotfiles#1009 Show when an agent last updated a Decision page](https://github.com/codekiln/dotfiles/pull/1009) adds one line to the `bring-codekiln-a-decision` skill, so agents in every harness set the property.
	- The work garden's translation of the definition, its open Decision pages and its copy of the check follow in its own pull request.
- ## How it is checked
	- `mise run logseq:entity:decision:human:check` runs as a commit-msg hook in each garden that keeps Decision pages, and refuses a commit with an AI trailer, such as `Co-Authored-By: Claude`, that adds or changes a Human Decision page without a new value in that format. `mise run logseq:entity:decision:human:test` exercises it. A commit without an AI trailer passes, so the check misses an agent that leaves its trailer off.
