created-by:: [[Person/Arjun-Kumar]]
logseq-entity:: [[Logseq/Entity/Article]]
date-created:: [[2026-12-02 Wed]]
see-also:: [[AI/The Bitter Lesson/Concept/Overview]], [[Idea/Preferences-That-Earn-Interest]]

- # [The bitter lesson for agent memory](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory)
	- ## Summary
		- [[Person/Arjun-Kumar]] of [[Hatchery]] argues that an agent searching its own raw event log beats dedicated memory systems. The agent queries the log with SQL and full-text search, and nothing is encoded or consolidated in advance. Compression waits until a question arrives, so no detail that question needs has already been summarized away.
		- The essay applies [[AI/The Bitter Lesson/Concept/Overview]]: general methods such as search beat hand-built structure, and the advantage grows as models get smarter.
		- Its conclusion: "Memory systems should focus on reducing the cost of search over an immutable event log."
	- ## Method
		- Arms compared:
			- raw logs: SQL and FTS5 search over the log, with no encoding or consolidation;
			- bare in-context learning with 500K tokens;
			- a log plus a wiki written by an after-task reflection step, which the essay calls dreaming;
			- published memory systems, including Mem0, Supermemory, Graphon, Hindsight and Honcho.
		- Benchmarks: DolphinBench (600 tasks), LongMemEval V1 and V2, BEAM from 100K to 10M tokens, and Continual Learning Bench.
		- Code: [clavia-labs/agent-memory-benchmarks](https://github.com/clavia-labs/agent-memory-benchmarks).
	- ## Results
		- DolphinBench with [[OpenAI/Model/GPT/5/6/Luna]]: raw logs 85.7% for $4.73, against Graphon 84.0% for $11.84 and Mem0 70.7% for $96.21. The essay notes that the Graphon and Supermemory numbers are self-reported.
		- Raw logs also lead LongMemEval V1 (94.6% on S, 92.2% on M) and all four BEAM sizes. On LongMemEval V2 they score 79.8%, behind AgentRunbook-C's 81.2%, which greps transcripts.
		- The lead grows with model strength. On DolphinBench, raw logs reach 87.2% with [[OpenAI/Model/GPT/6/Luna]], 90.5% with [[OpenAI/Model/GPT/6/1/Terra]] and 93.8% with [[OpenAI/Model/GPT/6/1/Sol]]. Bare in-context learning scores 74.0%, 82.8% and 91.7% at roughly 8 to 10 times the cost. On BEAM-10M, the step from GPT-6 Luna to GPT-6.1 Sol adds 13.8 points.
		- The wiki helps weak models and not strong ones. On Continual Learning Bench it adds 0.227 for Sonnet 5.5 and 0.134 for Haiku 5.5, but nothing measurable for the two strongest models. In the essay's words: "Wikis act as a scaffold for weaker models, while stronger models reconstruct what they need better from the raw event log."
	- ## Caveats in the essay
		- Searching on every turn costs time: "For user-facing applications where latency matters, we often want less inference compute within turns."
		- The essay proposes a layered design for making search cheaper but doesn't evaluate it.
		- BEAM prompts were tuned on 20 questions from BEAM-100K.
	- ## Notes
		- A colleague pointed me to this essay on [[2026-12-14 Mon]]. It bears on [[Idea/Preferences-That-Earn-Interest]]: keep the raw record of my feedback to agents, rather than only distilled rules.
