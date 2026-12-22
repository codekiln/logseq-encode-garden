logseq-entity:: [[Logseq/Entity/Discussion]], [[Logseq/Entity/Diataxis/Explanation]]
see-also:: [[Logseq/Entity/Feedback/Human]], [[Logseq/Entity/Decision/Human]], [[AI/App/Idea/Threadgarden]]

- # Human Feedback Discussion
	- Why Human Feedback sits beside Human Decision, how it compares with OpenSpec's proposal and review, and how much of the Threadgarden approach it uses.
	- ## Human Feedback sits beside Human Decision
		- [[Logseq/Entity/Decision/Human]] says that a page where the agent has already decided is not a Human Decision. A review of finished work is that case, so it needed an entity of its own.
		- The two share their frontmatter (`status::`, `asked-by::`, `date::`), their SCQA opening, and their closing sections that codekiln fills and the agent then completes. They differ in what the agent does while it waits. With a decision the agent holds the action until codekiln chooses among options. With feedback the work is already in place and stays as built unless codekiln says otherwise.
		- Making Human Feedback a kind of Human Decision was the alternative. Then every rule about decisions would apply to reviews: that the call is codekiln's alone, that the agent waits, that each option ends in a one-word reply. None of those hold for a review.
		- Both pages name the human, as `Decision/Human` and `Feedback/Human`, so the pair reads as the two things an agent brings to codekiln.
	- ## A feedback page is named by topic and date
		- A Human Decision is named `<Topic>/Decision/<Title>`, since a call is made once. Work is often reviewed more than once, so a feedback page adds the date: `<Topic>/Feedback/<YY>/<MM>/<DD>-<Title>`, the same dated shape [[Logseq/Entity/AI/Improvement]] pages use.
	- ## How it compares with OpenSpec
		- In [[OpenSpec]] the review comes before the work. An [[OpenSpec/Change/Proposal]] says why a change is needed and what changes, the design says how, and codekiln reads them before any task is carried out. Open questions sit at the end of `design.md` with an `<ANSWER_HERE>` placeholder under each, per [[My/Pref/Dev/AI/OpenSpec/Change/Design/Questions]]. When the change is archived, its specs are kept and the back-and-forth of the review is not.
		- A Human Feedback page keeps this much of that flow: a short statement of why the work exists, questions that each stand alone with the agent's context marked apart from codekiln's answer, and an answer slot directly under each question.
		- The differences follow from where the work lives. The review comes after a prototype exists, so codekiln reacts to real pages. The things under review are garden pages reached by links. And codekiln's answers and the outcome stay on the page, where a later reader can see what the feedback changed.
		- A repository that has an `openspec/` folder keeps using OpenSpec for changes to its conventions, tooling and config. Human Feedback covers work whose result is garden pages or something already built.
	- ## It uses Threadgarden's reply convention and waits on the rest
		- [[AI/App/Idea/Threadgarden]] is codekiln's idea that a conversation with an agent should live in the garden as blocks. Its first trial, [[AI/App/Idea/Threadgarden/Thread/26/12/19-tmux-Sessions-as-Garden-Entities]], used nested replies, with codekiln's blocks marked [[codekiln]].
		- A Human Feedback page uses that much: codekiln answers under the block they are answering, in a bullet that starts with [[codekiln]], and the agent replies beneath with [[AI/Response]]. Answering in place saves restating which question an answer belongs to.
		- The page keeps its fixed sections and its `status::`. A thread is open-ended and records a conversation. A feedback request has a start, a known set of questions and an end, and a later review needs to find the questions, the answers and the outcome in the same place on every page.
		- The rest of Threadgarden is unsettled. [[AI/App/Idea/Threadgarden/Problem/Garden-First-Agent-Conversation]] records that a later agent mistook a fictional example for the trial's protocol, and the key that told the agent where codekiln had written existed in one LazyVim for one session. Until Threadgarden has a written protocol, codekiln tells the agent in chat that the review is done.
		- When Threadgarden settles how a person sends a block to an agent, [[Logseq/Entity/Feedback/Human]] should adopt it for the [[codekiln]] bullets, and a feedback exchange that grows into a long conversation should continue as a thread linked from the page.
	- ## History
		- [[2026-12-22 Tue]] — codekiln asked for a page an agent gives them when it has designed something on their behalf and needs their review. [[Anthropic/Model/Claude/5/2/Fable]] wrote [[Logseq/Entity/Feedback/Human]] and its first instance, [[Logseq/Entity/Media/Feedback/26/12/22-Media-Entities-and-Human-Feedback]].
