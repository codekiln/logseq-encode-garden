logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-29 Tue]]
week:: 2026-W53

- ## Situation
	- My agents bring me calls that are mine on a [[Logseq/Entity/Decision/Human]] page, in text. Some of those calls depend on seeing something move, such as a request flow or a screen, so agents have also made short narrated videos to explain them.
- ## Complication
	- Those videos could be accurate in every frame and still fail to tell me what I was being asked. They toured screens, showed large tables and explained before stating the recommendation, so I had to rewind or ask. No page said what a decision video must do, and nothing checked whether a viewer understood one: the checks an agent ran covered only whether the file was built right.
	- My addendum, relayed by encode-manager on 2026-12-29: "A viewer should never have to rewind a hard scene. Introduce a complex idea visually once, then reinforce it right away by replaying or re-expressing it with slower pacing, zoom or animation, or a different visual perspective; each repetition must add understanding, not repeat narration. The cold-viewer comprehension eval is single-pass, no rewatch."
- ## Question
	- What must an agent in any harness do so that a video bringing me a decision communicates it on the first watch, and how does it know before I watch?
- ## Answer
	- An agent that makes a decision video now follows [[Decision-Video/Standard]]: it writes the ask line and a storyboard first, states the recommendation by the second beat, compares the options on one concrete scenario, explains with animated diagrams before any interface footage, reinforces each hard idea right away, keeps narration short and natural, checks the frames at phone size, and builds a 20 to 30 second proof before the full render. A reviewer who didn't build the video scores it against an explicit rubric, and a cold viewer watches it once and answers recall and decision questions, kept apart from the build checks. Each version keeps its storyboard, scores and feedback together.
	- This is justified because the standard's sources, the open-source design-agent's video skills, already show that value-first story order, a storyboard before rendering and an independent critic catch most failures cheaply, while their evals never measure comprehension; [[Decision-Video/Standard/Discussion]] cites each source at a pinned commit.
	- The class of mistake: an asset that is technically accurate but fails to communicate, judged by build checks alone, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]]. Videos are the example; the cold-viewer check and the rule that build checks never stand in for comprehension apply to any asset made for a reader.
- ## Where it lives
	- [[Decision-Video/Standard]]: the rules, the critique rubric, the acceptance test and the attention and time cost.
	- [[Decision-Video/Standard/Discussion]]: where each rule comes from, what the sources leave out, and the recommendation to build one harness-neutral skill instead of running a second agent platform.
	- [[Logseq/Entity/Decision/Human]]: points an agent that adds a video to a decision page at the standard.
- ## How it is checked
	- There is no mechanical check yet. The standard's own acceptance test, including the single-pass cold-viewer check, is run by the agent on each video; the recommended skill would carry it into every harness.
