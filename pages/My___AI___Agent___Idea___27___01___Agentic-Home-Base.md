date-created:: [[2027-01-01 Fri]]
see-also:: [[My/AI/Agent/Chief of Staff]], [[ChatGPT/Sites/Report/26/12/A-Rust-CLI-to-Publish-and-Sync-Database-Backed-Sites-Across-ChatGPT-Sites-Claude-Artifacts-and-GitHub-Pages]], [[ChatGPT/Sites]], [[Claude/Artifact]], [[Tool/Dictation]]

- # An agentic home base on the web
	- An idea for a site that is my home base with my agents whenever I'm on the web, whichever harness or model is doing the work. Nothing is built yet; this page records the idea.
	- In my words, [[2027-01-01 Fri]]:
		- > "I want to make something that is like almost like a site that can be my agentic home base when I’m on the web connected to the internet"
- ## One state, seen from the browser and the terminal
	- The home base keeps one shared state that a web page and a terminal both read and write: what my agents are working on, their reports, and the decisions waiting on me. An agent in a terminal and the page in a browser show the same items.
	- The page is portable. The same home base could be served from more than one host, with an adapter for each host, the way the site-sync design in [[ChatGPT/Sites/Report/26/12/A-Rust-CLI-to-Publish-and-Sync-Database-Backed-Sites-Across-ChatGPT-Sites-Claude-Artifacts-and-GitHub-Pages]] keeps one site's copies in step across hosts.
- ## Any environment can fill the chief's seat
	- The [[My/AI/Agent/Chief of Staff]] role is a seat that an agent in any environment, under any account, can take, and the next agent in the seat reads the same record.
	- Personal and work contexts stay apart by default. One home base holds one context's data, and the two meet only where I join them on purpose.
	- No model or harness is special. Any agent that can read and write the shared state can take the seat.
- ## What each host's documentation supports
	- [[ChatGPT/Sites]]: the public docs describe building and hosting a site from a conversation, storing structured data in Cloudflare D1 and files in R2, optional Sign in with ChatGPT, and plugins that load connected-app data under each visitor's own permissions on a workspace-private site. [[ChatGPT/Sites/Explanation/Per-User-AI-Access-to-a-Shared-Site-Through-MCP]] covers how an AI reaches a shared site.
	- [[Claude/Artifact]]: the public docs describe standalone output shown beside the chat that can be published and shared by link. [[Claude/Desktop/Capability/AI-powered artifacts]] call Claude from inside the page.
	- Unknown for both: a documented interface that a plain program, outside an AI chat session, can call to publish or update a site. The site-sync report found none on [[2026-12-12 Sat]]. An adapter for either host waits until its documentation describes one.
- ## Voice comes first
	- Moving my daily interaction from today's chat window to the home base depends on voice. Dictation has to work in the browser and in the terminal alike before the home base can replace the chat; [[Tool/Dictation]] lists the tools.
