date:: [[2026-12-21 Mon]]
see-also:: [[My/Principle/Own-the-System-Around-the-Models]], [[My/AI/Rule/Fix-the-Class-Not-the-Instance]]

- # Thoughts about complexity
	- I've been thinking about why [[Agent Systems]] drift toward complexity and what we can do to keep them simple.
	- ## The bus with a staircase
		- [When you ask Astra 6.3 to design a perfect SaaS system](https://x.com/interjc/status/2134283701404192900), posted by Justin (@interjc) on X on [[2026-12-19 Sat]] and viewed 3.1 million times. The video animates a double-decker bus that fits a fold-out staircase, hinge pins and locks into its floor to reach the upper deck. Every part works, and the whole thing is absurd. [[Astra 6.3]] is the model the joke names.
			- ![An animated bus with a fold-out staircase bolted to its floor, rising from the lower deck to the upper one, its hinge pin glowing yellow beside an arrow](../assets/.remote/logseq-encode-garden/My___AI___Agent___Design___Log___26___12___21-Mon-thoughts-about-complexity___Asset___Screenshot___Astra-SaaS-Bus-Staircase.png)
			- The frame is [[My/AI/Agent/Design/Log/26/12/21-Mon-thoughts-about-complexity/Asset/Screenshot/Astra-SaaS-Bus-Staircase/png]].
		- Replies, as X showed them on 2026-12-21. Replies marked as translated are X's translation from Chinese.
		  collapsed:: true
			- > Maybe it's because I'm a software engineer but I can't stop laughing at this and how ingeniously stupid it is, so much like codebases I've had to deal with
				- @_olocho, the top reply, 1.8K likes
			- > Every piece fits together perfectly—absolutely exquisite. The best part is that users have no idea it was designed this way and are all wondering where the tokens went
				- @utopiazh, translated
			- > I love how he turned the whole thing into something as complex as going to the Moon, but even after all the fixes it would still be incredibly uncomfortable.
				- @fdondi1
			- > Figures. Overengineered a problem that doesn't exist.
				- @brcha
			- > Every time this happens, I wonder if Ai is pretending to be clueless to make humans let their guard down.
				- @qianbi04, translated
			- > No, no, keep the first version. We'll use that new Tesla jet system to launch the upper half of the bus into the air just long enough to clear the bridge.
				- @KrisSchnee, offering the next layer of the same design
		- What makes it funny is that each step is locally reasonable. Ask for "perfect" and you get a solution to every problem the design itself created. Nobody stopped to ask whether a staircase belongs on a bus.
	- ## Turn each correction into something deterministic
		- [[Person/Lauren-Tan/YouTube/26/11/All-Code-Is-Slop-Except-Mine]], Lauren Tan's talk from SpaceXSI, is attempting to describe how we can fight back against this natural tendency AI tendency towards complicated solutions. Her team, which, I think, is building [[CursorAI]] on [[Electron]], ships thousands of agent pull requests a month and the application performance is actually getting better while the velocity of change is increasing, which is quite a claim to make. In general, the method her team uses is to refus to add complexity.
			- When she corrects an agent, the correction becomes a deterministic lint rule, a type, a directory boundary or a better API, not another line in AGENTS.md. A rule in prose can be argued with; a failing check can't. This reminds me of things I've heard [[Person/Boris Cherny]] say about his time at [[Meta]] and how he ended up turning everything into a [[Linter]] rule. ((e1cdb062-8f7f-4112-be3e-8f9137e150bf)) 
			- Anything that takes nuance to use well, such as React's `useEffect`, gets **banned** in product code. That problem is gone for good instead of caught in review each time. Wow, that's commitment to principles. 
			- One that really surprised me - their team found that code comments and markdown are places where agents tend to write down justifications for why the quick fix was fine. Her team banned 99% of comments, since they go stale and can't be enforced, and just led to bad behavior, in their view.
			- Another cool idea: the codebase is the agent's most important input, so quality of that input matters more than anything else. Whatever is in there, the agents that come next will reproduce that. So if the quality is 99th percentile, then agents will write high quality code. I've heard other people who are critical of AI coding refer to the term [[AI/Bobsled]] to refer what happens when AI is introduced into the codebase: the potential energy of the codebase tends to go down. We have to think of slop as entropy. 
		- Related to [[My/AI/Rule/Fix-the-Class-Not-the-Instance]] and [[My/Principle/Make Illegal States Unrepresentable]]: fix the type of mistake in a general way across agentic harnesses, and wherever possible, make the fix to it a deterministic check that runs.
	- ## Compression as a measure of understanding
		- [[3Blue1Brown/YouTube/26/11/This-algorithm-changed-how-I-think-about-compression]], part 3 of Compression is Intelligence, shows that a good predictor is a good compressor, and that a small model with the same predictive power as a large one counts as better compression. [[Person/Grant-Sanderson]] ties that to the idea that a clearer understanding uses a few general principles instead of many memorized facts.
		- There's some connection to [[Person/Claude-Shannon]]'s theory of communication here. If there is alignment in compression between the sender and the recipient, then communication can achieve intelligence. [[Person/Thich-Nhat-Hanh]] talked about how hell is a world where noone can understand what each other means. This is the [tower of babel]([[Tower-of-Babel]]). 
		- The video's last point lines up with hers: encoder and decoder stay in step only if every update is deterministic. Prose rules leave room for each agent to read them differently. Checks don't.
	- ## Open
		- This also reminds me of [[Person/Robert-Pirsig]]'s philosophy in [Zen and the Art of Motorcycle Maintenance]([[Person/Robert-Pirsig/Book/74/Zen-and-the-Art-of-Motorcycle-Maintenance]]) and his subsequent book, [Lila]([[Person/Robert-Pirsig/Book/91/Lila]]). In it he presents this idea of [static latching and dynamic evolution]([[Person/Robert-Pirsig/Metaphysics-of-Quality]]) as part of a sort of [cybernetic]([[cybernetics]]) process. We need to move [hill climbing]([[Hill-Climbing]]) as a process from the dynamic probabilistic space of fuzzy interpretation towards the static latching of determinism.
		- When an agent proposes a design, how do I ask it for the shortest description that still does the job, before it adds the staircase?
	- `-- AI(harness="Claude Code", model="claude-opus-5-5", search="thoughts about complexity log")`
