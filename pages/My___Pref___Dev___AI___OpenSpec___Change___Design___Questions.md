see-also:: [[OpenSpec/Change/Design]]

## Optional design questions
	- An open question never stops a change at its proposal. The agent writes `design.md` with its decision first, plus the spec scenarios and tasks for the option it recommends, so `openspec validate --strict` passes. Only a question that is truly mine goes under `## Open Questions`, per [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]].
	- `design.md` **MAY** if necessary end with two sections: `## Resolved Questions` and `## Open Questions`
		- each question is its own numbered heading: `### N - <question text>`
		- a resolved question is followed by its answer as prose
		- an open question is followed by an `<ANSWER_HERE>` placeholder for me to fill in
	- ### Put agent-supplied context for an open question in a blockquote
		- background the drafting agent adds to help me answer goes in a blockquote directly under the question heading, opening with a line like `> Context from the drafting agent, for question N.`
		- the `<ANSWER_HERE>` placeholder sits on its own line outside the blockquote
		- everything outside the blockquote is mine; without the marker, agent prose sits in the same position my answer would and I can't tell where it stops
		- on resolution, drop the blockquote and replace the placeholder with the answer, so `Resolved Questions` keeps the plain question-then-prose shape
		- the rule is mechanically checkable: every open question has exactly one `<ANSWER_HERE>` and no unquoted prose above it
- ## Keep `Resolved Questions` an append-only log; keep `Decisions` current
	- `Decisions` holds the current state of the design as living prose — rewrite it as understanding changes
	- `Resolved Questions` is a transcript of the dialog that produced those decisions — append new questions with the next number, never renumber or reorder past ones