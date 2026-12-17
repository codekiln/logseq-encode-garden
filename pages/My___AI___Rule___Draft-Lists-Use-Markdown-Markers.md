see-also:: [[My/AI/Rule/How to Communicate Effectively With Me/A block quote in a draft means I am quoting someone else]], [[My/AI/Rule/End-what-you-draft-for-me-with-my-AI-disclosure]]

- When AI drafts a [[Slack]] post, a [[JIRA]] comment, an email or a message for any other destination, each list item starts with a Markdown marker, `-` or `1.`. Never a bullet character such as `•`, `◦` or `▪`.
- The paste or connector that carries the draft to its destination converts Markdown lists. A bullet character arrives as literal text, and in [[Obsidian]] it breaks list rendering, linting and outline editing.
- This holds when the source shows bullets, such as a list copied from how Slack displays one. Rewrite it as a Markdown list. A pasted log quoted as someone else's words stays in a `>` quote or a fenced code block as written.
- A pre-commit hook in the gardens where I draft messages refuses a line that starts with one of these characters outside fenced code and `>` quotes.
- [[Example]] [[2026-12-17 Thu]]: a worker drafted a Slack poll with `•` bullets copied from how Slack shows a list, and its manager passed them on. I asked: "Why did you choose to use UTF-8 bullet points rather than Markdown?"
