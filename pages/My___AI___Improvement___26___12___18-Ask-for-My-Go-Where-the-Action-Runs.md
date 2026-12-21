logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- A managing agent no longer relays my go on a production action to the worker that runs it. It sends me to that worker's pane with a `tmux switch-client` target, or tells me I can do the action myself.
	- Before an agent puts up a picker, it checks whether the thing has already happened, and it asks in text when text will do, since an open picker holds back the agent's incoming messages.
- ## Why
	- On the morning of 2026-12-18 I said go on a deploy and a release merge in a managing agent's picker. The manager relayed both by message. Auto mode refused the relayed go, a worker asked me again in its own "Merge now?" picker, and after I merged the pull request myself the worker stayed on that picker while the message saying it had merged waited behind it.
- ## Where it lives
	- [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]] holds the rule, linked from [[My/AI/Rule/Hand-Me-One-Command-to-Run]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]] and [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]].
	- [dotfiles#619 docs(rules): ask for codekiln's go in the pane that runs the action](https://github.com/codekiln/dotfiles/pull/619) adds a pointer to the rule in the global rules every harness reads, for [dotfiles#618](https://github.com/codekiln/dotfiles/issues/618).
	- [logseq-encode-garden#756 ask for my go in the pane that runs the action](https://github.com/codekiln/logseq-encode-garden/pull/756) adds the rule, links it from the hand-off rules, and adds this page.
- ## How it is checked
	- Auto mode refuses an approval that arrives from another agent, which stops a relayed go at the moment it would act. Nothing lints manager briefs or agent messages, so the picker half has no mechanical check yet.
