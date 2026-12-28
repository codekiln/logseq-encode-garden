logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-28 Mon]]
week:: 2026-W53

- ## Situation
	- When an agent needs a call only I can make, it writes a Human Decision page in my garden and opens it beside the chat, following the `bring-codekiln-a-decision` skill in my dotfiles, which Claude Code, Codex and Copilot CLI all load. `prose:lint` flags single words my writing preferences rule out.
- ## Complication
	- The agent writes the page knowing the whole story, so it can't see what the page leaves out, and nothing checked that a page read clearly before it reached me.
	- On 2026-12-28 I sent a Decision page back unread: "in the same sense that many prs are not ready for my attention, [this page] is not ready for my attention. it's too full of grammar knots, lack of storytelling, jargon, especially needless jargon, etc." That afternoon I returned a garden pull request's Decision pages a dozen times for stand-ins I had to work out, one word used for two or three things, unexplained git and system terms, a story out of order, and details the decision didn't need.
- ## Question
	- How does a Decision page meet my writing standard before it reaches me, in every harness?
- ## Answer
	- Before the hand-off, the agent has a reader with no context review the page against [[My/Pref/Writing]], from one prompt that ships with the skill and names the faults I have sent pages back for. The agent fixes every fault the reader lists and starts a new reader until one replies `NO FINDINGS`. A harness with subagents uses a new subagent; one without, such as Codex, starts a second session in tmux that reports back by message.
	- This works like `check-pr-ready` for a pull request: I see a page only after it meets my standard. The class of mistake it fixes is an author's context hiding what the writing leaves out for a reader without it.
- ## Where it lives
	- [codekiln/dotfiles#1168 · a fresh reader reviews a Decision page before codekiln sees it](https://github.com/codekiln/dotfiles/pull/1168): the review step in the `bring-codekiln-a-decision` skill and its prompt, `references/fresh-reader-review.md`, for [codekiln/dotfiles#1167](https://github.com/codekiln/dotfiles/issues/1167).
	- [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]] names the step, so an agent reading my rules at session start knows the page gets a review.
- ## How it is checked
	- `test/decisions-on-a-page.sh` in my dotfiles checks that the skill folder Rulesync generates for each harness carries the step and the prompt, and that the prompt names each fault. Whether a page reads clearly takes a reader's judgment, so the review itself has no mechanical check.
