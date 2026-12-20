see-also:: [[AI/App/Idea/Threadgarden]], [[AI/App/Idea/Threadgarden/Thread/26/12/19-tmux-Sessions-as-Garden-Entities]], [[Agent/System]]

- # Garden-first agent conversation
	- ## Problem
		- Conversations with coding agents normally live in their terminal sessions, while the knowledge they produce belongs in the garden. Moving between those places makes it harder to keep the question, its context and the answer together and to return to them later.
		- The desired working environment has an AI agent in a [[tmux]] pane on the left and [[LazyVim]] with [[lsg]] on the right. Most conversation happens in garden blocks, with the editor pane zoomed; the agent pane remains available when something breaks or needs attention.
		- The [[AI/App/Idea/Threadgarden/Thread/26/12/19-tmux-Sessions-as-Garden-Entities]] used nested replies, attributed the agent once and marked codekiln's blocks explicitly. Its editor shortcut was local to one session. A later agent mistook a fictional example for the trial's protocol, showing that the current conventions are not reliably discoverable across harnesses.
	- ## Needs
		- A person can write a request in the garden, direct it to an agent and find the response beside the relevant block without losing work in the editor.
		- The conversation remains readable and navigable as ordinary Logseq content across sessions and agent harnesses.
		- Agents can discover and follow the current conversation conventions, including attribution and replies, without assuming an older example is authoritative. For example, garden replies use the [[AI/Response]] reference; an agent missed it when responding to this interaction.
		- The workflow fits alongside existing LazyVim and tmux guidance and makes the terminal available for diagnosis when the garden interaction fails.
		- Consider whether a rulesync skill shared across harnesses is an appropriate way to make this workflow available on explicit invocation.
