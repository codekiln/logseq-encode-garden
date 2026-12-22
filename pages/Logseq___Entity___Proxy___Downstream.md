logseq-entity:: [[Logseq/Entity/Definition]]
entity-tasks:: [[Logseq/Entity/Proxy/Downstream/mise/Task/behind]], [[Logseq/Entity/Proxy/Downstream/mise/Task/pin]]
see-also:: [[Logseq/Entity/Proxy/Downstream/Discussion]], [[Logseq/Entity/Proxy/Downstream/How-To/Follow-a-Page-From-Another-Garden]], [[Logseq/Entity/Proxy/Page]]
- # Downstream Proxy
	- In this garden, **Downstream Proxy** pages model a page that follows a page another [[Knowledge Garden]] owns: it says the same thing in its own garden's format, and carries what is needed to find out when its source has changed and to catch up.
	- ## Upstream and downstream
		- For any one page, one garden is **upstream**: it owns the page, and improvements are made there first. Every other garden that holds a version of that page is **downstream** of it.
		- The relation belongs to the page, never to the garden. A garden can be upstream for some pages and downstream for others, of the same garden or of several. Either side can be a [[Logseq]] garden, an [[Obsidian]] garden or plain Markdown, with any owner.
		- The typical case is an entity definition: one garden is in charge of what a Person or a Decision page is, and the others follow it.
	- ## What counts as an instance
		- A page whose properties carry `proxy-for`. Nothing else marks it: the page keeps whatever entity it is in its own garden, and needs no extra entity link.
		- The page may be a full translation of its source, such as an entity definition restated for another garden's format, or one paragraph that says what the source holds and links to it.
		- Not an instance: a page copied verbatim between two Logseq gardens and kept in step by [[Logseq/Entity/Proxy/Page/mise/Task/sync]]. That is a [[Logseq/Entity/Proxy/Page]], which needs no translating.
	- ## Properties
		- The four keys are the same in every garden. A garden with YAML frontmatter writes `key: value`; a Logseq garden writes `key:: value`.
		- `proxy-for` — required. The address of the source file on its code forge, on the default branch: `https://github.com/<owner>/<repo>/blob/main/<path>`, with `%20` for a space.
		- `proxy-source-commit` — the last commit to the source file that this page reflects, as the full hash. This is the source's version: git already numbers every change to the file, so no page keeps a version number.
		- `proxy-last-sync-date` — the day the source was last read, as `YYYY-MM-DD`.
		- `proxy-update-guide` — the address of the page that says how this page gets its updates, which is [[Logseq/Entity/Proxy/Downstream/How-To/Follow-a-Page-From-Another-Garden]] unless a garden keeps its own. With it, whoever opens the page, a person or an AI agent, can catch it up without knowing anything else about either garden.
		- [[Logseq/Entity/Proxy/Downstream/mise/Task/pin]] writes the last three, so nobody types a hash.
		- For example, a definition in an Obsidian garden that follows [[Logseq/Entity/Decision/Human]]:
			- ~~~yaml
			  proxy-for: https://github.com/codekiln/logseq-encode-garden/blob/main/pages/Logseq___Entity___Decision___Human.md
			  proxy-source-commit: 7b77dc401307fea03f7e802fd3c5c7532667a9ac
			  proxy-last-sync-date: 2026-12-22
			  proxy-update-guide: https://github.com/codekiln/logseq-encode-garden/blob/main/pages/Logseq___Entity___Proxy___Downstream___How-To___Follow-a-Page-From-Another-Garden.md
			  ~~~
	- ## Page shape
		- The page follows its own garden's shape for whatever kind of page it is. It says near the top which page it follows and that improvements go there first.
		- What the downstream garden adds for itself sits under headings that say so, such as *Translation for this garden* and *Local additions*. Catching up leaves those sections alone.
		- The two versions may differ in wording and layout. They may not differ in what they tell a reader to do.
	- ## Finding the instances
		- [[Logseq/Entity/Proxy/Downstream/mise/Task/behind]] lists every instance in a garden with its state: current, behind, or why it cannot be compared.
		- By hand: `rg -n '^proxy-for::? ' --glob '*.md'` from the garden's root.
	- ## Companion tasks
		- The two tasks named in `entity-tasks::` travel with this definition, per [[Logseq/Entity/Mise/Task]]. A Logseq garden that proxies this page with [[Logseq/Entity/Proxy/Page/mise/Task/sync]] receives them. Any other garden copies the three files, as [[Logseq/Entity/Proxy/Downstream/How-To/Follow-a-Page-From-Another-Garden]] shows.
		- They need only git and Python.
	- ## Relationship to other entities
		- **[[Logseq/Entity/Proxy/Page]]** — a verbatim copy between two Logseq gardens, refreshed by a task with no reading. Use it when both gardens are Logseq and the page needs no change. Use a Downstream Proxy when the formats differ or the downstream garden adds its own sections.
		- **[[Logseq/Entity/Definition]]** — the kind of page most often followed.
