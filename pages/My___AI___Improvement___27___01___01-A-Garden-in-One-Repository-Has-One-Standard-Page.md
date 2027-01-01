logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2027-01-01 Fri]]
week:: 2026-W53

- ## Situation
	- My gardens model each thing with an entity type. [[Logseq/Entity/Garden]] covers a body of linked notes that someone tends, and [[Logseq/Entity/Repo]] covers a source repository.
	- This garden lives in one repository, and it had two pages: a Garden page at [[My/Knowledge/Garden/logseq-encode-garden]] and a Repo page at [[Person/codekiln/GitHub/logseq-encode-garden]]. The Garden definition told agents to keep the two apart.
- ## Complication
	- The two pages described one thing twice. Each carried the published link and the source link, and an agent filing the next garden would split it the same way.
	- On [[2027-01-01 Fri]] I changed the rule: a garden that lives in one repository gets one page in its creator's namespace, with both types, an explicit creator, and aliases or pointers rather than duplicates.
- ## Question
	- Where does a garden's page live, and how many pages does it get?
- ## Answer
	- A garden that lives in one repository has one standard page, the repository's page in its creator's namespace, carrying both `Logseq/Entity/Garden` and `Logseq/Entity/Repo`, a `created-by::` link to the person or organization, and the published and source links.
	- A garden with no repository goes under its owner's person or organization namespace. Things that are truly distinct, such as a garden spread across several repositories, keep separate pages.
	- An older address stays as a short pointer page when it was already published. The published site follows an `alias::` only on its `#/page/` address, not at the alias's own path, so an alias alone would break a published link.
	- The class of mistake is one thing modeled as two pages because the definitions describe two entity types. When two types describe the same thing, one page carries both.
- ## Where it lives
	- [Encode Garden PR #1152: one standard page for a repository-backed garden](https://github.com/codekiln/logseq-encode-garden/pull/1152) changes [[Logseq/Entity/Garden]], makes [[Person/codekiln/GitHub/logseq-encode-garden]] the standard page, and turns [[My/Knowledge/Garden/logseq-encode-garden]] into a pointer.
- ## How it is checked
	- No mechanical check yet. An agent filing a garden reads [[Logseq/Entity/Garden]], and the standard page for this garden is its example.
