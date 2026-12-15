see-also:: [[Person/codekiln/GitHub/logseq-gardener]], [[My/AI/Rule/Show-a-Checked-Example-Before-Asking-Me-to-Decide]]

- [[Person/codekiln/GitHub/logseq-gardener]] matches what [[Logseq]] does by default. Where I prefer something different, my preference is a setting I turn on in my dotfiles, through an XDG user config or a per-repo override. It is never the default.
- # Parity means what Logseq's interface shows
	- The target is what a reader sees and does in the Logseq app. Logseq's database and its published export are tools for checking, not the target; where they disagree with the interface, the interface wins.
	- [[My Note]] [[2026-12-14 Mon]]
		- A page joins the graph the first time it is referenced as `[[X]]`, with no file. From then on `[[` completion offers it, and the Hierarchy on each namespace ancestor lists it. The file appears only when someone types into the page. Block references and embeds don't make pages, so the UUID-named pages in Logseq 0.10's database are artifacts.
- # Decision: Hierarchy rows for levels with no file
	- [[My Note]] [[2026-12-15 Tue]]
		- Logseq 0.10.15 lists every namespace level in a page's Hierarchy, including levels with no file. On `GitP/A/Session/26/10/22-Thu` it shows 6 rows: `Asset`, `Asset/Audio`, `Audio/Full`, `Full/mp3`, `Audio/Trimmed`, `Trimmed/mp3`. Only the two `mp3` pages have files.
		- I prefer what [Omit redundant generated-only rows from the bottom hierarchy · Issue #91 · codekiln/logseq-gardener](https://github.com/codekiln/logseq-gardener/issues/91) built: no row for a level with no file, and in the remaining rows the link to such a level is styled differently, with a dotted underline. [lsg/How To/Publish Selected Namespaces](https://codekiln.github.io/logseq-gardener/lsg/How%20To/Publish%20Selected%20Namespaces/) shows it: one row, `lsg / How To`, with `How To` dotted.
		- So lsg's default lists all 6 rows, as Logseq does, and #91's rendering becomes a setting my own sites turn on.
	- Evidence
		- Logseq's source makes a page for every prefix of a page file's name: [extract.cljc L194-203 at 0.10.15](https://github.com/logseq/logseq/blob/0.10.15/deps/graph-parser/src/logseq/graph_parser/extract.cljc#L194-L203).
		- Logseq 0.10.15's own frontend, rendering a fresh build of this garden, showed the 6 rows.
		- My Mac first showed 2 rows; its checkout was out of date. After a `git pull` and with the same page open, it showed 6.
