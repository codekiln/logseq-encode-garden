see-also:: [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], [[My/AI/Rule/Fix-the-Class-Not-the-Instance]], [[mise/upgrade/Decision/Report-That-Upgrade-Skips-Lockfile-Checksums]]

- An agent proposes or drafts a bug report, an issue or a pull request to a project I don't own only when I already maintain a fork of that project to work around the problem. Otherwise the agent records what it found where our workaround lives, and brings me no decision about reporting it upstream.
- # What the agent does
	- Before it drafts anything for an upstream project, the agent checks whether I keep a fork of it: `gh repo list codekiln --fork` lists my forks, and the repo's config shows whether we load the fork for this problem.
	- With such a fork, the report is worth my time: I already feel the pain, and the fork is what the report would let me drop. The agent drafts it and brings me the decision to send it, per [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]].
	- Without one, the agent writes the finding beside the workaround: in the comment, spec or doc that explains why the workaround exists, with the reproduction and what upstream's fix would let us remove. It doesn't draft a report, open a Decision page or ask me in chat.
	- An existing upstream report someone else filed is still worth linking from that comment, so we know when the workaround can go.
- # What it costs me
	- Nothing. Without a fork, the finding stays in our repo and no question reaches me. With a fork, I read one Decision page.
- # Why
	- [[2026-12-22 Tue]]: an agent brought me [[mise/upgrade/Decision/Report-That-Upgrade-Skips-Lockfile-Checksums]], asking whether to file a mise bug it had found and already worked around. I said:
		- > no. don't file. this is a waste of my time. it sounds potentially relevant, but i have better uses of my time. the amount of time it would take for me to validate this and word it in a way i'm comfortable with is out of sync with the value it would bring to the project or the amount of pain i feel. in general, i'm not going to submit bug reports to open source projects unless i'm already feeling enough pain because i've forked their repo to get around something.
	- A report goes out in my name, so I have to validate it and word it myself. That cost only pays off when the bug hurts enough that I keep a fork.
	- [[2026-12-22 Tue]]: an agent brought me [[nvim/Decision/Report-That-a-UI-Attached-at-Press-ENTER-Spins]], asking whether to report a Neovim bug with a plugin-free repro. I said no: "this is not likely to be a good use of my human attention. Submitting issues and making them relevant to the repository owner and making it clear that it's a high quality issue that deserves there time is only something I do if I'm feeling pain - usually if I've already forked their repo and am actively relying upon my fork until they update it." A well-evidenced bug still costs me the validation and wording.
