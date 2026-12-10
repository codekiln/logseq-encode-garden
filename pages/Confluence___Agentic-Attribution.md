created-by:: [[Atlassian]]
via:: [[2026-12-10 Thu]]
see-also:: [[Confluence/Content-Reviewer]], [[Claude/Code/Settings]]

- # Confluence agentic attribution
	- When an agent edits a [[Confluence]] page, Confluence lists it as a contributor. An agent working for a person shows as "[Agent] with [Human]", such as "Claude with Annie Claire". An agent that works on no one's behalf, such as an automation, shows under its own name only. Source: [Agentic attribution in Confluence](https://support.atlassian.com/confluence-cloud/docs/agentic-attribution-in-confluence/).
	- ## What codekiln saw, 2026-12-10
		- Opening Confluence while working on AI at Work, codekiln got the in-product announcement "Stay in the loop of any change: Review agent contributions alongside team edits in version history." Its Versions panel lists Claude, Rovo, Figma and Reviewer edits, each with the person they worked for.
		- codekiln: "That's kind of cool. It's a little bit like in GitHub when you can see attribution for an agent."
		- ![Confluence announcement "Stay in the loop of any change", with a Versions panel listing "Reviewer with Renee Tian", "Rovo with Annie Clare", "Claude with Mathew Bertrand" and "Figma with Aoife Bourke"](../assets/.remote/logseq-encode-garden/Confluence___Agentic-Attribution___Asset___Screenshot___Announcement-26-12-10.png)
			- Asset page: [[Confluence/Agentic-Attribution/Asset/Screenshot/Announcement-26-12-10/png]]
		- codekiln's context, in their words: "I haven't been using Confluence as a home base lately. I've been using GitHub as a home base. And just using Confluence as a publishing mechanism. Mostly because Confluence pages are just basically really dumb web pages and AI agents have traditionally kind of had a hard time editing them and making it look good."
	- ## Which agents get their own name
		- Atlassian's page sorts agents by how they reach Confluence:
			- Rovo has its own agent identity, and each agent built in Atlassian Studio gets a system user.
			- An external agent on version 2 of the [[Atlassian/MCP]] server is named by the client it declares, such as Claude, Cursor or ChatGPT.
			- An external agent on MCP version 1, or one using the Teamwork Graph CLI, shows up as one shared user for all such traffic.
		- The same identity appears beyond version history: in page analytics, as a comment's author, in notifications, in live presence avatars, and in audit logs where they are recorded.
		- Atlassian says it is "not a compliance or audit tool" and points to Atlassian Guard for compliance.
		- Not confirmed by a source I could read: Figma as a named agent (it appears only in the announcement's demo), the plan or edition this needs, and the rollout date. The community announcement, [Move fast with agents, without losing track of the work](https://community.atlassian.com/forums/discussion/3317604/move-fast-with-agents-without-losing-track-of-the-work), returned only its title to a web fetch.
	- ## The GitHub feature codekiln compared it to
		- A commit by GitHub's Copilot coding agent is authored by Copilot, with the developer who assigned the work "marked as the co-author", and its message links to the agent's session log. Source: [Risks and mitigations for GitHub Copilot](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations).
		- Any agent can get the same credit through a `Co-authored-by:` trailer in the commit message, as in [Creating a commit with multiple authors](https://docs.github.com/en/pull-requests/committing-changes-to-your-project/creating-and-editing-commits/creating-a-commit-with-multiple-authors). Claude Code adds `Co-Authored-By: Claude` by default; its `attribution` setting on [[Claude/Code/Settings]] changes that.
		- GitHub names the agent as the author and the person as co-author. Confluence names both on one line, agent first.
