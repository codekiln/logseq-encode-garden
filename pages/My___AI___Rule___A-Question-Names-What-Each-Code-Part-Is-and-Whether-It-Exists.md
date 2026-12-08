see-also:: [[My/AI/Rule/How to Communicate Effectively With Me]], [[My/AI/Rule/How to Communicate Effectively With Me/A pointer carries a link, an id with a slug, and a reason]], [[My/AI/Rule/How to Communicate Effectively With Me/Never make the reader resolve a reference]]

- A question you put to me stands on its own for a reader with a small context window. This holds for a question in chat, an open question in a design document, and a decision page.
- [[My Note]] [[2026-12-08 Tue]]
	- Twice today an agent asked me questions about code parts I didn't recognize. I couldn't tell whether they were proposed or already in the code. Explain what each one is and where it lives. Treat me as a human with a limited context window.
- # For every code part the question names
	- A code part is a function, a flag, a setting, a log key, a tool, or anything else I would otherwise have to go look up. For each one, the question says:
		- What it does, in plain words.
		- Whether it **exists today** or is only **proposed**. One that exists gets a link to its file and line, per [[My/AI/Rule/How to Communicate Effectively With Me/A pointer carries a link, an id with a slug, and a reason]]. One that is proposed names the change that proposes it, with a link to that change.
		- What each option changes for the people it affects.
	- Then the question gives your recommendation and the reason for it.
- # Example
	- Weak:
		- > Should `retry_on_timeout` default to on, given `MAX_WRITES`?
		- I can't tell whether either name is in the code, what either does, or who would notice the difference.
	- Good:
		- > `retry_on_timeout` is a setting proposed in the `add-write-retry` change, and it isn't in the code yet. When a write to the chat service times out, it would retry the write once instead of failing the user's turn. `MAX_WRITES` exists today in `chat/writer.py:42`, linked to that line on GitHub. It caps one turn at 20 writes to the chat service.
		- > With `retry_on_timeout` on, a user whose write times out sees the reply a few seconds late instead of an error. A turn that times out several times reaches the `MAX_WRITES` cap sooner, and the reply is cut short.
		- > With it off, the user sees an error and sends the message again. Nothing else changes.
		- > I recommend turning it on. A late reply costs the user less than a resend, and a turn rarely comes near 20 writes.
