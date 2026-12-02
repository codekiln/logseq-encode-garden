logseq-entity:: [[Logseq/Entity/Question]]

- # How can I control which chat thread responds to comments on a [[Claude/Artifact]]?
	- Asked the same way: how do I decouple an artifact from the chat that created it?
	- ## [[AI Answer]]
		- **Short answer:** The chat that answers comments is whichever session holds an armed watch on the artifact. By default that is the session that published it. The artifact itself is tied to no model and no chat, so you can move the job: stop the watch in the old session, then start one in the new session.
		- ```mermaid
		  flowchart LR
		    C[Comment sent to Claude] --> W{Which session holds an armed watch?}
		    W -->|by default| P[Session that published the artifact]
		    W -->|after a move| N[Session that started a new watch]
		  ```
		- ### How a comment reaches a chat
			- [[Answer/Official]] from [Claude Code Docs: Share session output as artifacts, Collect comments on an artifact](https://code.claude.com/docs/en/artifacts#collect-comments-on-an-artifact), which describes the comment threads Claude can answer.
				- After a session publishes an artifact, Claude Code watches that artifact for comments.
				- A writer activates a thread by sending a comment with **Send to Claude** or by mentioning `@claude` in it. Claude can reply to and resolve only an activated thread.
			- The `ArtifactComments` tool's own description adds two points. A plain comment wakes no session; Claude reads plain comments only when asked, with the tool's `read` action. A watch belongs to one session, and only a main-loop session can hold one: an interactive CLI or Desktop session, an SDK session, or a background session. A subagent, a teammate or a `claude -p` session can't.
		- ### Move the job to another session
			- The tool description gives the moves, and both use `ArtifactComments` with `action: "watch"`.
			- In the old session, stop the watch with `url` set to the artifact link and `on: false`. Calling `action: "watch"` with no `url` lists the session's watches first.
			- In the new session, start a watch with `url` set to the artifact link. Auto-replies arm only when you can edit the artifact and you gave its link in your own message in that session. A message relayed from another Claude session doesn't count. Text typed into the session's own input box does, including text sent with `tmux send-keys`.
			- Before the new session republishes the page, it reads the artifact with the `Artifact` tool's `read` action and builds on the version that comes back.
			- In the terminal, the same docs page says `/tasks` lists the artifacts a session is watching and can stop one ([Let Claude reply to comments on its own](https://code.claude.com/docs/en/artifacts#let-claude-reply-to-comments-on-its-own), which covers pausing and stopping replies).
		- ### What a move looked like in practice
			- These were observed on [[2026-12-02 Wed]], moving comment handling from a Claude Desktop chat to a Claude Code session in a terminal.
			- Claude Desktop showed no button to stop a watch. The Background tasks panel (`/tasks`) did not list it. The session's activity panel listed the artifact under Outputs, which shows that the session published it, not whether its watch was still running.
			- What worked was one cross-session message (`SendMessage`) asking the Desktop session to stop its own watch. It reported that a watch with auto-replies armed was running, and that it sent the stop.
			- After the artifact link was typed into the new session, the watch result said "watching for republishes", and the Claude Code status line showed "1 Artifact comment monitor". Comments then reached the new session.
			- An artifact made in Claude Desktop or on claude.ai can be updated, and its comments answered, from a `claude` session in a terminal or [[tmux]]. That worked well.
		- ### After a resume
			- Per the tool description, after `claude --resume` or `claude --continue` in an interactive terminal, the watch usually comes back on the artifact that session most recently published or read, along with watches that were replying to comments. Other clients may restore none, so check with `action: "watch"` and no `url`.
		- ### Why you would move it
			- A routine comment, such as a wording fix, can go to a cheaper or more focused model. The expensive long-running chat that published the artifact stays asleep, and nobody has to restart it.
