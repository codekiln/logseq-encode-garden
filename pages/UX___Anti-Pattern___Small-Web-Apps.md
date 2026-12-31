logseq-entity:: [[Logseq/Entity/Concept]]
see-also:: [[UX/Pattern/Small-Web-Apps]]

- # Anti-Patterns for Small Web Apps
	- These are recurring ways a small interface can hinder the task it exists to serve. The problem is the consequence for the person, not the interface element itself.
	- ## Layout
		- Identical card grids flatten importance: use a hierarchy that shows the main task and puts supporting information after it.
		- A dashboard of numbers that answer no recurring question adds a screen before useful work. Surface a meaningful task or status.
		- A large introductory image and slogan can push the purpose below the first view. Introduce the task and show its action first.
		- A chat box that hides all existing information forces people to ask before they can orient themselves. Expose the main information or common actions directly.
		- A feed with no reachable end or item address prevents a person from revisiting a location. Use a bounded list or stable item links, with a clear way to load more.
	- ## Interface elements
		- A long form that requires every possible attribute makes it hard to add one thing. Use the few fields needed now; add details later.
		- Icons alone can be difficult to interpret, especially on touch. Provide accessible names and visible labels where the meaning is unfamiliar.
		- A control that appears actionable but does nothing creates uncertainty. Implement the behavior, explain why it is unavailable, or leave the control out.
		- Synthetic data mixed with real submissions undermines trust. Mark demo data distinctly and remove it before a live collection begins.
		- Pop-up-only item views remove stable addresses and make navigation harder. Use a dedicated page when an item deserves a stable link.
