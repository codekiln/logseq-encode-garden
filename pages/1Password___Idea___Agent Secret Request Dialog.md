tags:: [[Idea]]
date-created:: [[2026-11-29 Sun]]

- # A dialog that shows what an agent wants before 1Password asks for Touch ID
	- The problem: [[1Password/Dev/CLI/1Password Access Requested PopUp]] names only the app asking, such as tmux. It doesn't say which agent, which item, or what the secret is for, so approving it with Touch ID is a guess. Once approved, it also gives that terminal session access to the whole account until 10 minutes of inactivity pass, not just the one item.
	- The idea: a command of my own that AI agents must call to get a [[1Password]] secret, instead of calling `op` or `fnox exec` themselves. It shows its own dialog first, and only then hands off to 1Password.
	- What the dialog shows, so I can decide before Touch ID appears:
		- which agent is asking: the tool, the session, the model, and the tmux window or worktree it runs in
		- which item and field, as a [[1Password/Dev/CLI/Secret Reference]]
		- the exact command that will receive the secret, and its working directory
		- the reason the agent gives, in its own words
	- Approve, and the command fetches the one secret and runs the given command with it. Deny, and the agent gets a refusal it can report.
	- Open questions
		- How to make agents use it: deny `op` and `fnox` in each agent's permission settings and allow only this command, or run agents as a user that can't reach the 1Password CLI at all.
		- Whether it replaces the 1Password prompt or comes before it. Coming before keeps Touch ID as the final step, but the 1Password prompt would still show only tmux.
		- How it fits with the fnox daemon, which caches secrets after the first prompt. See [[My/Pref/Dev/Tool/Secrets/fnox]].
	- Related
		- [[My/AI/Rule/Tell me before you ask 1Password for a secret]] asks agents to announce a request in the conversation. This dialog would show the same information in a way that doesn't depend on the agent following the rule.
