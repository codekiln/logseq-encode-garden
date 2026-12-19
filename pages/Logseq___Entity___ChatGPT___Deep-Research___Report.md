logseq-entity:: [[Logseq/Entity/Definition]]
entity-tasks:: [[ChatGPT/Deep-Research/mise/Task/footnotes]]
see-also:: [[ChatGPT/Deep-Research]], [[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]], [[Logseq/Entity/Question]]

- # ChatGPT Deep Research Report
	- In this garden, **ChatGPT Deep Research Report** pages hold one report that [[ChatGPT/Deep-Research]] wrote, converted to Logseq-Flavored Markdown with every citation kept as a URL footnote.
	- ## What counts as an instance
		- A report from a Deep Research run in ChatGPT, imported from its PDF and Markdown exports.
		- Not an instance: an ordinary ChatGPT answer, a report from another research tool, or a summary written about a report. A summary goes on the page that asked the question and links the report.
	- ## Naming
		- `<Topic>/Report/YY/MM/<Title>`, under the topic the research is about, with the report's own title in Title Case words joined by hyphens, per [[My/Principle/Referential-Transparency]].
		- [[Example]] [[Spotify/Report/26/12/TUI-and-CLI-Clients-in-December-2026]], stored as `pages/Spotify___Report___26___12___TUI-and-CLI-Clients-in-December-2026.md`.
		- Reports filed before this page existed also sit under `ChatGPT/Deep-Research/Report/YY/MM/`. They stay where they are.
	- ## Frontmatter
		- On new pages, include `logseq-entity:: [[Logseq/Entity/ChatGPT/Deep-Research/Report]]` so this type page indexes instances.
		- `cgpt-link::` the ChatGPT conversation that ran the research, such as `https://chatgpt.com/c/<id>`.
		- `date-created::` the journal page of the day the report finished.
		- `see-also::` the question or idea page that asked for the report, then the topic pages it is mostly about.
		- Shared frontmatter follows [[Logseq/Frontmatter]].
	- ## Page shape
		- One H1 with the report's title, and the report's own headings beneath it as `##` blocks.
		- Each claim the report cited carries its footnote, such as `[^3]`. The definitions sit at the end of the page as `- [^3]: https://…`, one URL each, every number defined once.
		- No ChatGPT citation markers such as `cite` or `filecite` remain.
	- ## Companion tasks
		- [[ChatGPT/Deep-Research/mise/Task/footnotes]] turns the Markdown export's citation markers into footnotes, with the URLs read from the PDF export.
	- ## Creating an instance
		- [[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]] runs the research in ChatGPT, waits for it, exports it and files the page.
	- ## Finding instances
		- Search with `rg -l 'logseq-entity:: .*ChatGPT/Deep-Research/Report' pages/`.
		- Older reports carry `tags:: [[ChatGPT/Deep-Research]]` or `cgpt-link::` instead.
	- ## Relationship to other entities
		- [[Logseq/Entity/Question]]: a question page often asks for the report. The question page answers in a few sentences and links the report; the report holds the evidence.
