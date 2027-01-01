date-created:: [[2027-01-01 Fri]]
see-also:: [[GitHub/PR]], [[AI/Agent/Idea/27/01/Attention-Bank]], [[My/Principle/Compounding-Human-Attention]]

- # Humanized Diffs
	- A **humanized diff** tells the story of a change to a document or a thing, so a person can review it in the order that matters. A typical diff is written for programmers and lists every change in file order. Nothing is built yet; this page records the idea, and the names are tentative.
	- [[My Note]] [[2027-01-01 Fri]]: a summary of what I said, not a transcript.
- ## Structure
	- It is built like a photo essay or a news story.
	- **Introduction.** Why the change was made and who it affects.
	- **Change sections, ranked by significance.** Each one shows the actual before and after text, expandable in its original context.
	- **Conclusion.** What the changes mean, and the decision or next step.
- ## Why rank by significance
	- My analogy: "sort of like huffman encoding but for the human brain". This is an analogy only, not literal Huffman coding. Huffman coding gives the most frequent symbols the shortest codes; a humanized diff gives the most significant changes the first and most attention.
	- A GitHub pull request lists files alphabetically, so the reviewer spends attention in an order that says nothing about which changes matter. Spending attention on the significant changes first is the point, as [[My/Principle/Compounding-Human-Attention]] describes.
- ## The evidence stays the diff
	- The deterministic underlying diff remains the evidence. Every section keeps exact source anchors and names the revision it compares.
	- The story explains scope, risks and uncertainty.
	- No change is hidden because it is less significant; it is ranked lower, not dropped.
	- The plain diff stays one step away.
- ## Path
	- Start with a conventional diff that is good enough, quickly.
	- Then evolve toward humanized review and storytelling.
	- A reusable tool could come out of this, possibly alongside [[AI/Agent/Idea/27/01/Attention-Bank]], since both aim to spend a person's attention where it pays off. The names "Attention Bank" and "Changer" are tentative.
