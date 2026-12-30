see-also:: [[My/Principle/Intelligence-Ratchet]], [[My/Principle/Own-the-System-Around-the-Models]], [[Idea/Preferences-That-Earn-Interest]], [[My/AI/Continual-Learning-Policy]], [[My/AI/Rule/Rules-Start-Dynamic-and-Latch-Static]]

- # Compounding Human Attention
	- Human attention is the scarce input to an AI system. Every minute a person spends with it, whether correcting it or simply using it, should leave the system better for the next minute, so that the same quality costs less attention over time.
	- Deliberate feedback, such as a correction or a review comment, is one kind of attention. Ordinary use carries signals too: the edits a person makes to a draft, the suggestions they accept or reject, and the places in a recorded session where they hesitate, retry or give up.
- # How to use the signals
	- **What a person says outranks what the system infers.** A stated preference holds over any pattern drawn from behaviour.
	- **An inferred pattern is a hypothesis.** A pause might mean confusion or might mean the person stepped away. Check a pattern with the person, or against more cases, before treating it as a preference.
	- **Capture only with permission, and keep it in its scope.** Record behaviour only where the person agreed to it, keep it inside the privacy boundaries that [[Idea/Preferences-That-Earn-Interest]] describes, and anonymize what leaves that scope.
	- **Turn repeats into something reusable.** A pattern that keeps coming back becomes a fixture, an eval case or a tool that every harness, model and machine can use, per [[My/Principle/Own-the-System-Around-the-Models]]. The Latch step of [[My/Principle/Intelligence-Ratchet]] is where this happens.
	- **Measure the attention it costs.** Track how much attention, and how many corrections, each kept outcome takes, at comparable quality. The number should fall.
- # How it relates to the Intelligence Ratchet
	- [[My/Principle/Intelligence-Ratchet]] lowers what a capability costs in model reasoning. This page lowers what it costs in a person's attention. Attention feeds the ratchet: what people do and say supplies the cases that Discover finds and Latch holds.
	- [[My/AI/Continual-Learning-Policy]] is a proposal, not yet adopted, for applying both ideas to my own agents. Its table of signals lists where each kind of attention is already recorded.
- # Examples
	- A writer edits an AI draft and keeps some sentences. The kept and changed sentences become before and after pairs, with no comment from the writer, as [[Idea/Preferences-That-Earn-Interest/Discussion/Analysis/Fable/26/12/15/0620-ET-Record-what-codekiln-already-does-and-ask-for-one-keypress-at-most]] proposes.
	- A player agrees to have a playthrough recorded. Retries and long pauses point at hard spots, and the player confirms which ones were real before they become test cases. The playthrough example on [[My/Principle/Intelligence-Ratchet]] follows it through all four steps.
- # Where the name comes from
	- I adopted it on [[2026-12-30 Wed]] beside [[My/Principle/Intelligence-Ratchet]], in [codekiln/logseq-encode-garden#1105 · codify the Intelligence Ratchet and Compounding Human Attention principles](https://github.com/codekiln/logseq-encode-garden/issues/1105).
