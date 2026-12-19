see-also:: [[My/AI/Rule/Hand-Me-One-Command-to-Run]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]], [[My/AI/Rule/Dev/Workflow/Sub-Agents]], [[My/AI/Rule/Managers-Hand-Work-to-Workers]]

- My go on a production action, or on any action auto mode guards, belongs to the agent that will run the action. I give it in that agent's pane, or I do the action myself. A managing agent never relays it to another agent by message; it tells me which pane runs the action.
- # A managing agent sends me to the pane
	- Never relay my approval to another agent by message. Auto mode refuses an approval that arrives from a peer, so the worker asks me again, and I have answered twice.
	- Tell me which pane runs the action, with its `tmux switch-client -t <session>:<window>` target, or tell me I can do the action myself.
	- My go on a plan, such as "start the worker" or "write the pull request", is still yours to pass on. The go that stays in the pane is the one for the action itself: a deploy, a merge to production, a release.
- # Before you bring the decision, check that the question is still open
	- Before you put a decision in front of me, check whether the thing has already happened: the pull request merged, the deploy ran, the ticket moved. I may have done it myself while you worked.
	- Bring it on a Decision page, per [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]], never in a picker. An open picker also holds back every message sent to you until I answer it, including the one saying the question is moot.
- [[Example]] [[2026-12-18 Fri]]: I said go on a deploy and on a release merge in a managing agent's picker. The manager relayed both by message to the workers that would run them. Auto mode refused the relayed go, and one worker put up its own "Merge now?" picker. I merged the pull request myself. The worker stayed on its picker, and the manager's message saying the pull request had merged waited behind it.
