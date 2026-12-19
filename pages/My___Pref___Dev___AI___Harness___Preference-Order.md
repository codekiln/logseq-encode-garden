see-also:: [[My/AI/Continual-Learning-Policy]], [[Claude/Code]], [[Codex/CLI]], [[CursorAI/CLI]], [[GitHub/CoPilot/CLI]]
date:: [[2026-12-18 Fri]]

- # Which coding-agent harness I prefer, and how each is billed
	- When a job could run on more than one harness, an agent picks the first with headroom in this order, in my words from [[2026-12-18 Fri]]: "claude > codex > cursor-agent > copilot (usage)".
		- 1. [[Claude/Code]], on a seat.
		- 2. [[Codex/CLI]], on a seat.
		- 3. [[CursorAI/CLI]], on a seat.
		- 4. [[GitHub/CoPilot/CLI]], billed by use, which is what "(usage)" marks.
	- I have seat-based pricing in three of the four harnesses: "I have seat-based pricing in 3 of four harnesses". So a run on those costs a share of a seat I already pay for, and the limit that matters is the seat's window, not dollars. Only Copilot spends money per use.
	- Spare capacity on any harness is for my own work first. Background work such as evals may use at most 5% of my daily usage of a harness, plus room a window would otherwise lose at its reset, per [[My/AI/Continual-Learning-Policy]]. In my words from [[2026-12-18 Fri]]: "i'm also comfortable with evals taking up usage if it's not being used."
	- Checking usage is the agent's job, never mine. An agent does not ask me how much of a harness I have used. It uses the harness's own CLI or API where one exists. Otherwise it opens the harness's usage page in my regular signed-in Chrome through the Claude in Chrome tools and reads the numbers. In my words from [[2026-12-18 Fri]]: "i must not get prompted by a dumb ai that they don't have a tool to check their usage. the canonical way to check usage is to use my regular logged in chrome and check usage if they don't have a tool. maybe there will eventually be a cli for this." When a CLI appears, it replaces the browser step. If the browser step fails, the agent skips eval runs on that harness for the day and says so in the tend summary; it still does not ask me.
	- Usage pages:
		- [[Claude/Code]]: https://claude.ai/settings/usage
		- [[Codex/CLI]]: https://chatgpt.com/codex/settings/usage
		- [[CursorAI/CLI]]: https://cursor.com/dashboard/usage and https://cursor.com/dashboard/spending
		- [[GitHub/CoPilot/CLI]]: https://github.com/settings/billing, then "AI usage" in the side bar
	- The detail of what to read and how is in [[My/AI/Continual-Learning-Policy]], under "How the tend run measures daily usage".
