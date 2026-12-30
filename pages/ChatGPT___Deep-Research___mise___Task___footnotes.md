logseq-entity:: [[Logseq/Entity/Mise/Task]]
task-owner:: [[Person/codekiln/GitHub/logseq-encode-garden]]
task-config-root:: .
task-name:: chatgpt:deep-research:footnotes
task-entrypoint:: mise-tasks/chatgpt/deep-research/footnotes
task-files:: {"mise-tasks/chatgpt/deep-research/footnotes":"mise-tasks/chatgpt/deep-research/footnotes"}
source-link:: https://github.com/codekiln/logseq-encode-garden/blob/main/mise-tasks/chatgpt/deep-research/footnotes
see-also:: [[Logseq/Entity/ChatGPT/Deep-Research/Report]], [[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]]

- # Turn Deep Research Citations Into Logseq Footnotes
	- Reads a [[ChatGPT/Deep-Research]] report's Markdown export and its PDF export, and writes the Markdown with each citation marker replaced by a footnote whose definition is the cited URL.
	- The Markdown export marks citations with ChatGPT's own markers and carries no URLs. The PDF export carries the URLs as numbered links. The task pairs them in order.
	- ## Invocation
		- Run from the garden checkout, with absolute paths:
			- ~~~sh
			  mise run chatgpt:deep-research:footnotes --run-check ~/scratch/run-check.json --pdf ~/Downloads/report.pdf --markdown ~/Downloads/deep-research-report.md --output ~/scratch/report-footnoted.md
			  ~~~
		- Without `--output`, it writes to stdout.
	- ## Inputs and outputs
		- `--run-check` is the JSON line the `chatgpt-deep-research` skill's `scripts/check-run.js` printed for the run. The task stops unless its `verdict` is `full` and it counts at least one search, so a run that searched nothing never becomes a report page.
		- Each web citation marker becomes `[^n]`. A URL cited more than once keeps the lowest number the PDF gave it, and the task appends one `[^n]: <url>` line per unique URL.
		- Local file citations, `filecite` markers, are removed. They point at files in the ChatGPT conversation, not at the web.
		- It prints a count, such as `Restored 101 citation groups to 41 unique URL footnotes`.
	- ## Side effects
		- Writes only the `--output` file. The exports are read and left in place.
	- ## Dependencies
		- Python from mise, and `pdftohtml` from Poppler on the PATH.
	- ## Failure and recovery
		- `this run did not search the web with the full Deep Research model`: ChatGPT ran its lightweight model or searched nothing. File no report; [[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]] says what to tell codekiln.
		- `No clickable citation anchors found in PDF`: the PDF has no links. Export it again from the report's download menu.
		- Fewer PDF anchors than citation groups: the PDF and the Markdown come from different exports. Export both again from the same report.
		- No citation markers in the Markdown: the export lost them or the report cited nothing. `--allow-no-citations` accepts the second case.
	- ## Source and help
		- ~~~sh
		  mise run chatgpt:deep-research:footnotes --help
		  ~~~
