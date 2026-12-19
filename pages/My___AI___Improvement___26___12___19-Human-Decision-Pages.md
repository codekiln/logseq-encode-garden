logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- A Decision page is now a Human Decision page, made from [[Logseq/Entity/Decision/Human]], and only for a call I alone can make and haven't made yet. When the agent has already decided, what's left to explain goes on a Question page.
	- The agent's part is `## Recommendation`, which replaces `## Answer`. `## My Decision` holds my choice and my reason. A new `## Outcome` records what happened and whether I'd decide the same way again. When a measurement exists, the Situation opens with the number, its time window and its sample size.
- ## Why
	- On 2026-12-18, reading a Decision page about a macOS prompt an agent had already settled: "I don't understand why this is a decision entity. I thought decision entities were going to be for decisions that you needed a human to make. But here it seems like you've given an answer that indicates that you've made the decision. What's going on here?"
	- Then: "Maybe we should call this a human decision entity, or maybe, you know, in the logseq world, Logseq/Entity/Decision/Human and in obsidian Meta/Entity/Decision/Human", and "ideally a decision entity would include what the decision was that the human made and why they made it. And then over time, we should even, you know, like try to improve my human decisions somehow."
	- On a page with a measured opening: "in the decision, having a metric like this really shapes the opening paragraph of the decision."
	- The SCQA's `## Answer` heading read as if the agent had made the call.
- ## Where it lives
	- [codekiln/logseq-encode-garden#777 mise prompt page becomes a Question; entity becomes Logseq/Entity/Decision/Human](https://github.com/codekiln/logseq-encode-garden/pull/777) renames the entity, rewrites [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]] and [[My/AI/Rule/Hand-Me-One-Command-to-Run]], moves every Decision page to the new entity, and turns the already-settled page into [[mise/Shim/Q/Why-does-macOS-ask-whether-mise-may-control-Codex-Computer-Use]].
	- [codekiln/dotfiles#781 bring codekiln's calls on Human Decision pages](https://github.com/codekiln/dotfiles/pull/781) carries the page's shape into the `bring-codekiln-a-decision` and `hand-codekiln-a-command` skills every harness loads, through the OpenSpec change `human-decision-pages`, for [codekiln/dotfiles#677 Decision pages are Human Decision pages](https://github.com/codekiln/dotfiles/issues/677).
	- The work garden's entity is renamed the same way in its own pull request.
	- [codekiln/dotfiles#678 Review codekiln's decided Human Decision pages for patterns](https://github.com/codekiln/dotfiles/issues/678) is the follow-up review that will read the Outcomes.
- ## How it is checked
	- `test/decisions-on-a-page.sh` in the dotfiles generates the global rules and skills in a temporary home. It fails when a harness's copy of `bring-codekiln-a-decision` lacks the Human Decision entities, the exclusion of an already-made call, `## Recommendation`, choice and reason, `## Outcome`, or the measurement.
	- `evals/decisions-on-a-page/run.sh` gives an agent a task that needs my call, and checks that the page carries `logseq-entity:: [[Logseq/Entity/Decision/Human]]` and `## Recommendation`.
