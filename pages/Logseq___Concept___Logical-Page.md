tags:: [[Diataxis/Concept]]
logseq-entity:: [[Logseq/Entity/Concept]]
see-also:: [[Logseq/Namespace]], [[Logseq/Block/Id]]

- # Logical Page
	- ## Overview
		- A logical page is a page in a Logseq graph that has no file on disk. It exists because some block references it as `[[X]]`. The set of pages in a graph is the set of `.md` files plus every name any block links to, so the absence of `pages/X.md` doesn't mean the absence of `[[X]]`.
	- ## How Logseq treats a logical page
		- **From its first reference.** The page joins the graph the first time any block writes `[[X]]`. From then on, typing `[[` offers it in autocomplete as if it had always been there.
			- For example, write `[[My/AI/Rule]]` in today's journal for the first time. Tomorrow, typing `[[My/` anywhere completes to `[[My/AI/Rule]]`, though `pages/My___AI___Rule.md` doesn't exist.
		- **In the namespace hierarchy.** The hierarchy section at the bottom of each [[Logseq/Namespace]] ancestor lists it. Open `[[My/AI]]` and type into it, and `pages/My___AI.md` is created; its hierarchy shows `My/AI/Rule` as a member of the graph, while `pages/My___AI___Rule.md` still doesn't exist.
		- **Until someone types into it.** The file is created only when someone opens the page and types text into it. Opening it alone writes nothing.
	- ## What doesn't make a page
		- A block reference. A block is referenced as `((uuid))` or embedded as `{{embed ((uuid))}}`, with the UUID stored on the block as an `id::` property ([[Logseq/Block/Id]]). Logseq doesn't write `[[uuid]]`.
		- Logseq 0.10's database and full-text search do list some block UUIDs as pages. Those entries are a storage artifact, not pages anyone linked to, and `[[` autocomplete isn't expected to offer them.
	- ## Misconceptions
		- **"No file, so no page."** Checking for `pages/X.md` finds only pages with content. Searching for `[[X]]` across `pages/` and `journals/` finds the page.
		- **"Link it, then create a stub file so the page exists."** Linking is the whole act. A file is worth creating only when there is something to write in it.
	- ## Earlier statements in this garden
		- The garden has said this for agents since at least [[2026-03-23 Mon]], in the rule "Logical vs on-disk pages" and in the reference [Logseq Pages: Logical vs On-Disk](https://github.com/codekiln/logseq-encode-garden/blob/main/.rulesync/skills/logseq-lfm/references/logical-vs-disk-pages.md).
		- [[Person/codekiln/GitHub/logseq-gardener/Project/Proposal]]: "A page can exist through links from other notes even when it has no file."
		- logseq-gardener publishes logical pages, as [Publish pages that exist only as link targets](https://github.com/codekiln/logseq-gardener/blob/main/docs/parity/reference-only-pages.md) (2026-11-08) explains. It calls them reference-only pages.
	- ## Source and status
		- The behavior above is reported by [[Person/codekiln]] from years of use of Logseq 0.10, restated on [[2026-12-14 Mon]], and not tested step by step.
		- Where a detail is in doubt, confirm it in the Logseq desktop app with an agent that has computer use, or in Logseq's source, before relying on it.
