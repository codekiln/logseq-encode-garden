see-also:: [[My/Pref/Dev/AI/Harness/Preference-Order]], [[My/AI/Continual-Learning-Policy]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]]

- Checking how much of a coding-agent harness I have used is your job, never mine. Never ask me for the numbers, and never ask me to open a usage page or read it out.
- In my words from [[2026-12-18 Fri]]: "i must not get prompted by a dumb ai that they don't have a tool to check their usage. the canonical way to check usage is to use my regular logged in chrome and check usage if they don't have a tool. maybe there will eventually be a cli for this."
- # Where to read it
	- 1. The harness's own CLI or API, where one exists.
	- 2. Otherwise, the harness's usage page in my regular signed-in Chrome, through the Claude in Chrome tools. Read the numbers off the page.
	- When a CLI appears for a harness, it replaces the browser step.
	- Usage pages:
		- [[Claude/Code]]: https://claude.ai/settings/usage
		- [[Codex/CLI]]: https://chatgpt.com/codex/settings/usage
		- [[CursorAI/CLI]]: https://cursor.com/dashboard/usage and https://cursor.com/dashboard/spending
		- [[GitHub/CoPilot/CLI]]: https://github.com/settings/billing, then "AI usage" in the side bar
- # When it fails
	- If the browser step fails, skip eval runs on that harness for the day and say so in the tend summary. Still don't ask me.
	- What to read and how is in [[My/AI/Continual-Learning-Policy]], under "How the tend run measures daily usage".
