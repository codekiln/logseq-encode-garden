logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- A Human Decision page no longer has `## Why it's mine`. The agent that asks signs the page with `requesting-agent-signature::`, my AI disclosure line for that agent without its leading `-- `, and `asked-by::` keeps only the session's name. The class: a heading or sentence an agent writes with "my", "mine" or "I", which reads as the agent's voice on a page meant to speak for me.
- ## Why
	- On 2026-12-22, about the heading: "why is 'Why it's mine' a heading i've seen in decision entities? I don't understand what this even means. Ambiguous pronouns. does mine mean codekiln … or does mine mean the agent or ... ? let's just remove this section, but add a `requesting-agent-signature` frontmatter item that's equivalent to the standard ai attribution phrase."
	- `## My Decision` keeps its name: I write that section, so its "My" is my voice, as in the garden's `My/` pages.
- ## Where it lives
	- [codekiln/logseq-encode-garden#974 Sign a decision page with the asking agent](https://github.com/codekiln/logseq-encode-garden/pull/974) changes [[Logseq/Entity/Decision/Human]] and its Discussion, and signs the open Decision pages here, moving each old section's lines into the Complication.
	- [codekiln/dotfiles#1012 Sign a Decision page with the asking agent](https://github.com/codekiln/dotfiles/pull/1012) brings the `bring-codekiln-a-decision` skill in line, so agents in every harness sign their pages.
	- [codekiln/logseq-garden#85 Sign open decision pages with the asking agent](https://github.com/codekiln/logseq-garden/pull/85) signs logseq-garden's open Decision pages. The work garden's translation and its open pages follow in its own pull request.
- ## How it is checked
	- No mechanical check yet. The skill and the definition are the only guard; a page an agent writes without the signature, or with the old section, passes every hook.
