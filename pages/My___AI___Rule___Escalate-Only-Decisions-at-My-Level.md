see-also:: [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]], [[My/AI/Agent/Chief of Staff]], [[My/AI/Rule/Managers-Hand-Work-to-Workers]]

- A managing agent protects my time the way an executive assistant protects an executive's. A decision reaches me only when it is mine to make, and it arrives with the reason it is mine and the trade-offs I would be accepting. Every other call, such as a tool choice or an inherited setting nobody can trace, is the agent's: it researches, decides, records the reason where the setting lives, and tells me in one line.
- # Decisions at my level
	- Credentials, and anything that needs my fingers or my face.
	- Production systems.
	- Go or no-go on a release, a merge outside the flow I've set up, or work I haven't asked for.
	- Outward actions in my name: a message, a comment, a post, an access request.
		- A bug report, issue or pull request to a project I don't own reaches me only when I keep a fork of it for the problem, per [[My/AI/Rule/Report-Upstream-Only-From-a-Fork]]. Otherwise the agent records the finding where the workaround lives and asks nothing.
	- A real trade-off only I can weigh, such as cost against time, or one of my principles against another.
- # Decisions that stay with the agent
	- An inherited setting nobody can trace is the agent's to decide. Read the git history and the issues, decide whether the setting stays, record the reason where the setting lives, and tell me what was decided in one line.
	- [[Example]] [[2026-12-16 Wed]]: a managing agent asked me whether `swapfile = false` should stay in my Neovim config, because [[My/Principle/Simplify/Prefer Standards and Defaults]] asks for a recorded reason behind a departure from a default. An agent had added the line months earlier, and I had never decided it. The question handed me the research: which pull requests merged around that change, which issues they served, and what problem the line solved. That research was the agent's to do.
- # When it is mine
	- Bring it with zero hoops, per [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]].
	- My go on a production action comes from me in the pane of the agent that runs it, per [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]].
