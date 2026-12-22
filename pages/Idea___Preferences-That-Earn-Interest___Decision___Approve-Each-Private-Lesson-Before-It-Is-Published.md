logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-22 09:44 EST
asked-by:: `writing-feedback-design`, for `aise-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-fable-5-2", search="Approve-Each-Private-Lesson-Before-It-Is-Published")`
date:: [[2026-12-22 Tue]]
see-also:: [[Idea/Preferences-That-Earn-Interest]], [[Idea/Preferences-That-Earn-Interest/Discussion/Analysis/Fable/26/12/22/0929-ET-Check-writing-before-it-leaves-the-agent-and-learn-from-what-codekiln-changes]]

- # Should codekiln approve each writing lesson from work before it is published in this garden?
- ## Situation
	- On [[2026-12-22 Tue]], 249 pull requests carried a comment with the retired `codekiln-review` skill's prefix, `AI (codekiln-review): `: 214 in codekiln's own repositories and 35 at work. The count comes from the inventory saved when the skill was retired, plus one pull request the skill reviewed later that day.
	- [[Idea/Preferences-That-Earn-Interest/Discussion/Analysis/Fable/26/12/22/0929-ET-Check-writing-before-it-leaves-the-agent-and-learn-from-what-codekiln-changes]] designs the writing skill that replaces it. That design is proposed; nothing in it is built yet.
	- In the design, every correction codekiln makes at work stays in the work garden and improves writing at work. A lesson leaves work for this public garden only as a **lesson**: the class of fault in plain words, an invented weak and good sentence on an unrelated subject, and codekiln's own words about the fault with each name replaced by a bracketed kind. The sentence codekiln corrected never leaves.
	- Two checks run at work before any lesson is copied out, and both are proposed:
		- A script refuses a lesson that contains a name, link or ticket key from the work garden's own lists, or that shares a run of six or more words with any work record.
		- A fresh agent at work reads only the lesson and tries to name the project, person or customer it came from. The lesson fails if the agent names any.
	- This garden already holds examples codekiln published in this form. [[My/AI/Rule/Fix-the-Class-Not-the-Instance]] quotes codekiln with a name replaced: "You were gonna make a rule specific to [that vendor]?" [[My/AI/Rule/How to Communicate Effectively With Me/Never make the reader resolve a reference]] quotes an agent's paragraph "with the script names and ticket changed".
- ## Complication
	- A push to a public repository can't be taken back: anyone can read the branch the moment it is pushed, and copies may be cached. A lesson that names something from work would be public under codekiln's name, and the cost would fall on codekiln's standing with their employer. A revert doesn't undo that, which is why this call is codekiln's.
	- Nobody has measured how often the script and the agent would miss a name, because neither exists yet.
	- codekiln has said that approving rules is a slog and that a backlog to review won't be kept up.
- ## Question
	- Before a lesson from work is published here, does codekiln read and approve its exact text, do the two checks publish it without codekiln, or does no lesson leave work?
- ## Recommendation
	- codekiln approves each lesson, with one word, at the moment they make the correction. When codekiln corrects a fault at work that the work records already show several times and the public records lack, the agent in that session shows the lesson's exact text and asks for one word. A lesson codekiln skips stays at work and is never offered again, so no backlog forms.
	- The reason: the two checks are untested, and a miss can't be undone. Each approval is also a measurement. Once twenty lessons have been approved with no edit by codekiln, the agent that runs the lesson script brings this question back with that record, and `automatic` becomes a fair choice.
	- Lessons should be rare. Six of every seven pull requests in the retired skill's history are in codekiln's own repositories, where a correction is already public or stays in the private home garden.
- ## Options
	- ### codekiln approves each lesson's exact text
		- What codekiln would see in the work session, built here from an example already on [[My/AI/Rule/How to Communicate Effectively With Me/Never make the reader resolve a reference]]:
			- > Publish this lesson? Fault: a pronoun whose antecedent sits more than a sentence away. Weak: "The tool's automatic mode skips empty messages. Its manual mode writes one message by hand." Good: "The Python script `restore-reply.py` skips a message whose text is empty. It can also overwrite one message named by its id." Reply `yes` or `skip`.
		- Costs codekiln about ten seconds for each lesson, at a moment they are already looking at the fault.
		- Nothing drawn from work becomes public unseen by codekiln.
		- Reply `approve`.
	- ### The two checks publish without codekiln
		- Costs codekiln no time. The lesson appears in this garden through a pull request the agent merges, and codekiln can read it afterwards.
		- A name both checks miss is public before codekiln sees it.
		- Reply `automatic`.
	- ### No lesson leaves work
		- Costs codekiln no time and carries no risk. The lesson script is never built.
		- A fault codekiln corrects only at work keeps appearing in agents' writing at home until codekiln corrects it there too.
		- Reply `never`.
- ## Evidence
	- codekiln's request on [[2026-12-22 Tue]], relayed by `aise-manager`: "Every piece of feedback that comes from work needs to be anonymized in a certain way."
	- [[Idea/Preferences-That-Earn-Interest]], under "The constraint: I keep information silos": "Anonymized versions of some pieces of writing might be able to cross."
	- [[Idea/Preferences-That-Earn-Interest]], under "My time and motivation are part of the cost": "Judging and approving rules is very different from teaching. That sounds like a slog to me, not fun."
	- [[Idea/Preferences-That-Earn-Interest/Discussion/Analysis/Fable/26/12/15/0601-ET-Approve-a-rule-inside-its-private-area-before-any-copy-leaves]] explains why approval must come before the push to a public repository.
	- [[My/AI/Continual-Learning-Policy]], under "codekiln's attention": a trade-off is codekiln's "only when undoing the choice would cost more than a revert in one of codekiln's own repositories".
- ## My Decision
	- **Choice:**
	- **Reason:**
- ## Outcome
	-
