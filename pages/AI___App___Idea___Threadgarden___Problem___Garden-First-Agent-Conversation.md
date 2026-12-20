see-also:: [[AI/App/Idea/Threadgarden]], [[AI/App/Idea/Threadgarden/Thread/26/12/19-tmux-Sessions-as-Garden-Entities]]

- # Garden-first agent conversation
	- ## Problem
		- I have come to dislike chatting with AI, particularly in terminal-based chat.
			- perhaps i will eventually write a bit more about this to explore exactly what my pain points are. if, in the process, you (AI) need more information here, let me know and you can interview me in voice. 
		- I keep as much of my existence inside of [[Logseq]] [[Knowledge Gardens]] as I can. I would prefer to use [[lsg]] and [[Logseq Flavored Markdown]] to interact with agents in such a way that our entire interaction ends up in one of my logseq gardens.
		- i want an [[Agent/System]] in [[tmux]] where AI is in a pane on the left and [[LazyVim]] with [[lsg]] is on the right. Most of the interaction with the AI would happen in [[Logseq/Block]]s, with the editor pane zoomed; the agent pane remains available when something breaks or needs attention. AI and I would interact in the garden according to a convention that evolves to meet my needs over time. in time, [[AI Knowledge Gardening]] using this interaction paradigm will be my primary method of interacting with AI.
		- Claude and I prototyped this in [[AI/App/Idea/Threadgarden/Thread/26/12/19-tmux-Sessions-as-Garden-Entities]]. 
			- in that session, we used nested replies. the exact agent was attributed once. we marked my blocks explicitly with [[codekiln]]. A later agent mistook a fictional example for the trial's protocol, showing that the current conventions are not reliably discoverable across harnesses.
		- if you search throughout this knowledge garden you'll find various examples of places where i have interacted with AI. early on, in the era of copy and paste to AI, I used [[ChatGPT/Response]] or a similar Response type of attribution. in many places, I used [[My Note]], [[My/Response]], etc to refer to myself.
	- ## Needs
		- A person can write a request in the garden, direct it to an agent and find the response beside the relevant block without losing work in the editor.
		- The conversation remains readable and navigable as ordinary Logseq content across sessions and agent harnesses.
		- Agents can discover and follow the current conversation conventions, including attribution and replies, without assuming an older example is authoritative. For example, garden replies use the [[AI/Response]] reference; an agent missed it when responding to this interaction.
		- The workflow fits alongside existing LazyVim and tmux guidance and makes the terminal available for diagnosis when the garden interaction fails.
		- Consider whether a rulesync skill shared across harnesses is an appropriate way to make this workflow available on explicit invocation.
