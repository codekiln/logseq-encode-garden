logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Claude/Artifact]], [[ChatGPT/Sites/Q/To what extent is it possible, either using Claude artifacts or using ChatGPT sites, to have a database that backs the site?]], [[ChatGPT/Sites/Explanation/Per-User-AI-Access-to-a-Shared-Site-Through-MCP]]

- # Can an AI add items to the Make a Book Group Site without clicking through the page?
	- Asked 2026-12-11: can people's AIs add principles, ideas, techniques and Brainstorm use cases to the Make a Book Group Site, a tutorial site for an AI at Work session, through a small API, with a "download a skill" button that teaches their AI how? The site has a ChatGPT Site copy and a Claude artifact copy, each with its own database.
	- The full research, evidence and build plan are on a Question page in a work knowledge garden that is not public.
	- ## [[AI Answer]]
		- **Claude artifact: yes, with limits, and no API to build.**
			- A colleague's Claude with the claude-artifacts connector can call `db_write` on the artifact. The artifact's rules let each person write only `members/<their id>`, the one document that holds all their rows, so the platform credits each row to the right account.
			- Nothing checks the fields: the page's Claude save path skips the field check, and the database has no field rules. The skill has to carry each collection's fields and limits, and read the document before writing it back. The page escapes stored text when it shows it, so a bad row can't run script.
			- Open: the people invited to the session hold the commenter role, and writing needs the Contributor (`interact`) level. One `db_whoami` from a commenter settles whether they can write.
		- **ChatGPT Site: not today; yes after a code change.**
			- The Site's Worker already has `PUT /api/<collection>/<id>` with the same field checks as the page, but it needs a signed-in ChatGPT visitor.
			- [[Answer/Official]] from [OpenAI: Data and connections](https://learn.chatgpt.com/codex/sites/data-and-connections): the only token for scripts is a Sign in with ChatGPT bypass token, and "Bypass requests have no signed-in visitor identity", so the Worker would refuse it.
			- [[Answer/Official]] from [OpenAI: Hosting a plugin with ChatGPT Sites](https://help.openai.com/articles/20001547): a Site can host an MCP server that ChatGPT uses as a plugin. Sharing the Site doesn't share the plugin, each coworker installs it and connects their own account, and Enterprise workspaces start with MCP plugin creation turned off. The page doesn't say whether a tool call carries the caller's identity.
		- **Download a skill: yes for Claude.**
			- [[Answer/Official]] from [Anthropic: Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude): a claude.ai user uploads a skill folder with a `SKILL.md` as a ZIP. The artifact can serve the ZIP with its `downloads` capability.
			- [[Answer/Official]] from [OpenAI: Build skills](https://learn.chatgpt.com/codex/build-skills): ChatGPT skills use the same `SKILL.md` folder, but OpenAI documents no upload in ChatGPT and says "For reusable distribution of your own skills, prefer plugins."
		- **Order to build it:** the Claude skill first, since it needs no server code; then an MCP endpoint in the ChatGPT Site's Worker that reuses its existing checks, once a test call shows the caller's identity arrives.
