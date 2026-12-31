logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- [[My/AI/Rule/Check-My-Harness-Usage-Yourself]] says agents read my harness usage themselves, from each harness's CLI or from its usage page in my regular signed-in Chrome. The research behind it is [[ChatGPT/Deep-Research/Report/26/09/Autonomous-Usage-Quota-Discovery-for-Claude-Code-Codex-CLI-GitHub-Copilot-CLI-and-Cursor-Agent]].
- ## Complication
	- On [[2026-12-31 Thu]] an agent asked about usage opened an in-app browser instead of following the rule. That browser showed a different signed-in account. The methods worked out the day before were on the rule page, but nothing led the agent there, and the rule didn't name the methods that had worked: `/usage` in a temporary Claude Code session and `account/rateLimits/read` over `codex app-server`.
- ## Question
	- How does an agent with a usage question, on any computer and in any harness, find the methods that work and use them?
- ## Answer
	- The rule page now opens with its published URL and the questions that should send an agent to it, such as "how much usage is left", "which model should this worker use" or a usage-limit menu in a pane. It lists the methods verified on [[2026-12-31 Thu]] for each harness, with the primary source read that day, and the mistakes to avoid: an in-app browser, spending a limit reset without my go, and treating an unknown reading as empty or unlimited.
	- The rule index [[My/AI/Rule]] and [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] point usage questions to the page, and the research report carries a dated section on what changed.
	- The class of mistake: knowledge an agent needs is in the garden, but no cue at the point of work leads to it, so the agent improvises.
- ## Where it lives
	- [codekiln/logseq-encode-garden#1138](https://github.com/codekiln/logseq-encode-garden/issues/1138), "Make harness quota discovery reusable across agents and computers": the request.
	- [codekiln/logseq-encode-garden#1140](https://github.com/codekiln/logseq-encode-garden/pull/1140), "docs(ai): lead usage questions to the usage rule": the page changes.
	- [codekiln/dotfiles#712](https://github.com/codekiln/dotfiles/issues/712), [#1240](https://github.com/codekiln/dotfiles/issues/1240) and [#1323](https://github.com/codekiln/dotfiles/issues/1323): the skill that sends every harness to the rule page, and private readings shared across computers, owned by dotfiles-manager.
- ## How it is checked
	- A Sonnet subagent with no context was asked only "how do I check my Claude Code and Codex usage?". Started in this garden, it listed `pages/` for usage, found the link on [[My/AI/Rule]], read the rule page and answered with the `/usage` and `account/rateLimits/read` methods and the in-app browser warning, in three steps.
	- No mechanical check runs yet. The skill in the dotfiles issues would add a trigger in every harness.
