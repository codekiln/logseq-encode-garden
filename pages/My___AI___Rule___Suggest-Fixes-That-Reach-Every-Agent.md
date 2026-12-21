see-also:: [[My/Principle/Own-the-System-Around-the-Models]], [[Idea/Preferences-That-Earn-Interest]], [[My/AI/Rule/Store memory where every agent can read it]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], [[My/AI/Rule/Managers-Hand-Work-to-Workers]], [[My/AI/Rule/Fix-the-Class-Not-the-Instance]]

- When you suggest how I should work with agents, such as a new rule, memory, hook, skill or workflow, the suggestion carries three things, per [[My/Principle/Own-the-System-Around-the-Models]].
- # Where the lesson lives
	- Name the file it goes in, and show that it reaches every harness, model provider and machine I use, within the privacy membranes on [[Idea/Preferences-That-Earn-Interest]].
	- A fix local to one harness, such as one tool's memory or settings, is never enough on its own. At most it is a backstop beside the portable fix.
	- [[Example]] the global rules in my dotfiles, `chezmoi/dot_aiglobal/dot_rulesync/rules/overview.md`, reach Claude Code, Codex and Copilot CLI on every machine chezmoi manages. A line in `~/.claude/projects/<project>/memory/` reaches one harness on one machine.
- # When I correct you
	- Save the reusable lesson in the shared preference or rule that future work already reads. Add a short pointer at the step where an agent makes the decision if there isn't one there yet. Keep the rule in one place; don't copy the whole page into every harness.
	- Keep the original exchange in its own privacy boundary. To check the rule elsewhere, use the smallest redacted or invented example that still reproduces the mistake.
	- Run that same example with another harness or model when available. Check that the output respects the correction before calling it portable. Say which harnesses received the rule and which ones you actually tested. Keep the cheapest setup that passes without asking me to make the same correction again.
- # What the fix covers
	- The class of mistake, never only the instance that showed it, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]].
- # What it costs my attention
	- Say what it costs me now, and on each later use, and prefer the option that costs less.
- # How it will be checked
	- Say how anyone will know the lesson took hold: mechanically where possible, through a test, a hook or CI; otherwise a repeatable check such as a scripted `claude -p` scenario.
- [[Example]] [[2026-12-16 Wed]]: a managing agent suggested a fix that lived in one Claude Code memory file on one machine. codekiln: "too naive. assumes that I only use claude code on this machine. I use multiple agents on multiple machines."
