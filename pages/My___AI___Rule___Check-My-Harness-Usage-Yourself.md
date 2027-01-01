see-also:: [[My/Pref/Dev/AI/Harness/Preference-Order]], [[My/AI/Continual-Learning-Policy]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], [[ChatGPT/Deep-Research/Report/26/09/Autonomous-Usage-Quota-Discovery-for-Claude-Code-Codex-CLI-GitHub-Copilot-CLI-and-Cursor-Agent]]

- Published at https://codekiln.github.io/logseq-encode-garden/My/AI/Rule/Check-My-Harness-Usage-Yourself/, so an agent on any computer, in any harness, can read it.
- Checking how much of a coding-agent harness I have used is your job, never mine. Never ask me for the numbers, and never ask me to open a usage page or read it out.
- In my words from [[2026-12-18 Fri]]: "i must not get prompted by a dumb ai that they don't have a tool to check their usage. the canonical way to check usage is to use my regular logged in chrome and check usage if they don't have a tool. maybe there will eventually be a cli for this."
- # When to read this page
	- Come here before you answer or act on any of these:
		- "How much usage is left?", "am I near a limit?", or how much of an allowance a harness has.
		- Which harness or model a worker should use, or whether there is room to start another worker or an eval run.
		- A pane that shows a usage-limit message or menu, such as Claude Code's "You've hit your 5-hour limit" or its `/rate-limit-options` menu.
	- On [[2026-12-31 Thu]] an agent asked about usage opened an in-app browser instead of following this page, so the methods worked out the day before went unused.
- # Where to read it
	- Run `mise run usage:report` from my dotfiles first. It opens with a table of every harness's pools, each with the share used, when it resets, when it was read and whether the reading is fresh, stale, exhausted, reset or unknown. A timer collects fresh readings every quarter hour with the methods below. Before starting a worker, `mise run usage:report --pool-state --harness <harness> --model <model>` prints the pools that worker would draw on and exits 0 with room, 3 when one is exhausted and 4 when one is unknown. [codekiln/dotfiles#1343 · usage:report shows each harness's live usage and reset](https://github.com/codekiln/dotfiles/pull/1343).
	- When `usage:report` shows a pool as unknown or stale, or isn't installed, use the harness's own CLI or app server. When it returns nothing, read the harness's usage page in my regular signed-in Chrome through the Claude in Chrome tools (`mcp__claude-in-chrome__*`, and the `chrome-browser` skill). Read the numbers off the page.
	- None of these methods sends a model request, and none extracts a credential.
	- ## [[Claude/Code]]
		- Start a separate, temporary Claude Code session in its own tmux window, wait for the normal prompt, then type `/usage` as a literal slash command and read the panel. Close the session afterward. On [[2026-12-31 Thu]] this worked and used no tokens.
		- The panel shows the current session's limit, weekly limits including any model-specific window, reset times, and activity stats. It can leave out another model's pool, so a model missing from the panel is unknown, not unused. When the panel leaves out the model you need, read that model's pool on the usage page below.
		- The status line can also show usage: Claude Code sends `rate_limits.five_hour` and `rate_limits.seven_day`, each with `used_percentage` and `resets_at`, to a configured status-line command. The fields appear only for Pro, Max and Ultra subscribers, and only after the session's first API response, so they are as fresh as the last session.
		- Fallback: [Settings, Usage](https://claude.ai/settings/usage) in my regular Chrome. This also worked on [[2026-12-31 Thu]].
		- Sources, read [[2026-12-31 Thu]]: [Claude Code docs, commands](https://code.claude.com/docs/en/commands) for `/usage` ("Show session cost, plan usage limits, and activity stats"; `/cost` and `/stats` are aliases), and [Claude Code docs, status line](https://code.claude.com/docs/en/statusline) for the `rate_limits` fields.
	- ## [[Codex/CLI]]
		- Run `codex app-server` over stdio, send `initialize`, then the `initialized` notification, then `account/rateLimits/read`, one JSON object per line. This worked on [[2026-12-31 Thu]].
			- ```json
			  {"method": "initialize", "id": 0, "params": {"clientInfo": {"name": "usage-check", "title": "Usage check", "version": "0.1.0"}}}
			  {"method": "initialized", "params": {}}
			  {"method": "account/rateLimits/read", "id": 1}
			  ```
			- Keep the server's input open until the line with `"id": 1` arrives on its output; that line is the reply. Closing the input early can end the server before it answers.
		- Keep each bucket under `rateLimitsByLimitId` by its `limitId`, with `usedPercent`, `windowDurationMins` and `resetsAt`, and the time you read it. Take the window length from the reply, because it varies by plan. The docs don't say which model a bucket meters, so report every bucket by its `limitId` and `limitName`. When choosing a worker and you can't tell which bucket meters it, go by the bucket closest to its limit.
		- Fallback: [Codex usage settings](https://chatgpt.com/codex/settings/usage) in my regular Chrome.
		- Source, read [[2026-12-31 Thu]]: [Codex App Server](https://learn.chatgpt.com/docs/app-server), section "Rate limits (ChatGPT)".
	- ## [[CursorAI/CLI]]
		- Read [Dashboard, Usage](https://cursor.com/dashboard/usage) and [Dashboard, Spending](https://cursor.com/dashboard/spending) in my regular Chrome. This worked on [[2026-12-31 Thu]].
		- The dashboard shows the reset as a date, with no time. Record the date alone.
		- Cursor's CLI docs now list `/usage` as "View credit usage or manage billing". Nobody has tried it as a source yet, so the dashboard stays the method. The Admin API's spending endpoints apply only to a team account.
		- Source, read [[2026-12-31 Thu]]: [Cursor CLI, using the agent](https://cursor.com/docs/cli/using).
	- ## [[GitHub/CoPilot/CLI]]
		- `gh api /users/<login>/settings/billing/ai_credit/usage`, which needs the `user` token scope; otherwise [GitHub billing settings](https://github.com/settings/billing), then "AI usage" in the side bar, in my regular Chrome. This method was not re-checked on [[2026-12-31 Thu]]; its detail is in [[My/AI/Continual-Learning-Policy]].
- # Which model a worker uses
	- Opus for most real work, Sonnet for very easy tasks, and Fable only for exceptional ones. Compare models across harnesses by what each can do and by the quota each has left, read with the methods above.
	- Keep a reserve for my own interactive work: when the window a worker would draw on is above 90% used before it resets, the line [[My/AI/Continual-Learning-Policy]] uses for eval runs, move the worker to another harness whose reading has room. Choose a lighter model instead only when it draws on a separate window. When a harness's reading is unknown, say so, and prefer a harness whose reading you have.
	- Source: [codekiln/logseq-encode-garden#1138](https://github.com/codekiln/logseq-encode-garden/issues/1138), "Make harness quota discovery reusable across agents and computers", filed [[2026-12-31 Thu]].
- # Mistakes to avoid
	- Use my regular signed-in Chrome, never an in-app browser. On [[2026-12-31 Thu]] an in-app browser showed a different signed-in account, so its numbers were someone else's view.
	- A usage page can offer to reset a limit or spend an entitlement, such as the Claude dashboard's reset offers that the CLI doesn't show, or Codex's `account/rateLimitResetCredit/consume`. Reading that an offer exists is fine. Using one is my decision: bring it to me with the `bring-codekiln-a-decision` skill, and never use one on your own.
	- A reading you can't get is unknown. Don't treat unknown as exhausted, and don't treat it as unlimited. Say which methods you tried and what each returned.
	- Record each reading with its date, source, pool and how fresh it is. Two harnesses that draw on one shared allowance count once.
	- Readings are private. Never put a percentage, an account ID or what I was working on in this garden, a pull request or a commit.
- # When it fails
	- If every method fails for a usage question, report the reading as unknown and list the methods you tried and what each returned. Still don't ask me.
	- For eval runs, skip that harness for the day and say so in the tend summary.
	- What to read for evals and how is in [[My/AI/Continual-Learning-Policy]], under "How the tend run measures daily usage".
- # Background
	- The research behind these methods is [[ChatGPT/Deep-Research/Report/26/09/Autonomous-Usage-Quota-Discovery-for-Claude-Code-Codex-CLI-GitHub-Copilot-CLI-and-Cursor-Agent]], with a section on the methods current as of [[2026-12-31 Thu]].
	- A skill that sends every harness here on a usage question, and a private store of readings shared across my computers, are tracked in my dotfiles: [codekiln/dotfiles#712](https://github.com/codekiln/dotfiles/issues/712), [#1240](https://github.com/codekiln/dotfiles/issues/1240) and [#1323](https://github.com/codekiln/dotfiles/issues/1323).
