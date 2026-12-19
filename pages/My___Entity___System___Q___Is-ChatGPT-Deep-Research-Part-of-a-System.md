logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Logseq/Entity/ChatGPT/Deep-Research/Report]], [[My/AI/Continual-Learning-Policy/Decision/Garden-Is-the-System-of-Record-for-Agent-Standards]]

- # Is ChatGPT Deep Research part of a system, and how does it become one?
	- [[My Note]] [[2026-12-19 Sat]]
		- > I've now had claude do this a dozen times, of initiating in chatgpt.com a chat-based deep research, waiting for it to come back, then importing it, parsing the pdf for citations ... is it obviously part of a system? what's the smallest thing I could say to recommend this standard system? also, how can we get it added as a system?
	- ## [[AI/Response]] from [[Anthropic/Model/Claude/5/5/Opus]]
		- ### Before [[2026-12-19 Sat]], it was not
			- Only the import had a written process, and it lived in a skill file, `logseq-import-chatgpt-deep-research`. Starting the run in Chrome, waiting for it and exporting it were written nowhere; each agent worked them out again from screenshots.
			- Report pages had no entity type. They carried `tags:: [[ChatGPT/Deep-Research]]` or `cgpt-link::`, under two naming patterns.
		- ### The smallest thing to say
			- "ChatGPT Deep Research:" followed by the question, in chat or in a journal block. Linking [[ChatGPT/Deep-Research]] beside a question does the same.
			- The word ChatGPT matters: "deep research" alone also matches a built-in skill that searches the web from the agent's own session.
		- ### How it became a system
			- A system in [[My/Entity/System]] is an entity type whose definition page declares the tasks that work with its instances, through `entity-tasks::` on [[Logseq/Entity/Definition]]. [[Logseq/Entity/Proxy/Page]] was the first; its sync task imports a page's definitions and tasks into another garden together.
			- Deep Research now has the same parts:
				- [[Logseq/Entity/ChatGPT/Deep-Research/Report]]: what a report page is.
				- [[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]]: the whole run, from the prompt in Chrome to the filed page.
				- [[ChatGPT/Deep-Research/mise/Task/footnotes]]: the citation step, as a mise file task the definition declares.
				- The skill `chatgpt-deep-research`, which only names those pages, so an agent finds them from the phrase.
			- The steps in Chrome stay on the how-to page. They need the agent's browser tools, which a mise task can't call.
