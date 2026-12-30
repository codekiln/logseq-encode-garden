logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-30 Wed]]
week:: 2026-W53

- ## Situation
	- My agents make pages, screens, programs, messages, reports and videos for me and for people I send them to. My rules on communication, such as [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]], name frustrations I have already hit, and [[Decision-Video/Standard]] checks whether a cold viewer understands a video. A recipient is the person who reads or uses what an agent makes.
- ## Complication
	- Outside decision videos, no rule asked an agent to think about the recipient before designing, or to use the finished thing as the recipient before calling it done. Agents fixed the one artifact I corrected, and the next artifact repeated the same kind of frustration. A list of empathy reminders would not have helped: an agent can tick every item without looking at the screen.
	- My request, filed as [codekiln/logseq-encode-garden#1102](https://github.com/codekiln/logseq-encode-garden/issues/1102) on 2026-12-30: "Human feedback should compound into better future behavior, not just repair the last artifact." It asks for concrete evidence, "not a generic empathy checklist or claims of model emotion".
- ## Question
	- What must an agent in any harness do, before and after building something for a person, so that it finds what would frustrate that person before they do?
- ## Answer
	- An agent now follows [[My/AI/Rule/Walk-Through-It-as-the-Recipient-Before-and-After-Building]]. Before the design, it writes a five-line model of the recipient, taken only from what the recipient has written down, and answers five questions: what they expect first, what they do first, what will frustrate them, what can wait behind a click, and the shortest path. After building, a reviewer who didn't build it walks the real artifact with a realistic fixture and screenshots at phone and desktop width, asking Nielsen Norman Group's four cognitive-walkthrough questions at each step. Each finding names a step and its evidence; a review with no findings lists what it walked and why each question came out clean. A correction from the recipient becomes a rule with a before and after example that can be tested.
	- This is justified because the cognitive walkthrough is an established inspection method for seeing an interface from a new user's side, and progressive disclosure is an established way to keep the first view short; both are cited on the rule page. Requiring a step and evidence for each finding is what keeps the review from being ticked off unread.
	- The class of mistake: an artifact judged from the builder's side only, so the recipient finds its frustrations, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]]. Decision videos were the earlier instance; [[Decision-Video/Standard]] now names its ask line and cold-viewer check as this rule's two reviews.
- ## Where it lives
	- [[My/AI/Rule/Walk-Through-It-as-the-Recipient-Before-and-After-Building]]: the two reviews, what a finding is, where results go, and a synthetic example.
	- [[Decision-Video/Standard]]: points its audience line and cold-viewer check at the rule.
	- [[My/AI/Rule/How to Communicate Effectively With Me]] and [[My/AI/Rule/How to Communicate Effectively With Me/Attempt to Hold a Space of Empathy for the Capabilities of Humans]]: link the rule.
	- [codekiln/logseq-encode-garden#1103](https://github.com/codekiln/logseq-encode-garden/pull/1103) docs(ai-rule): walk through what you make as the recipient, before and after building: the pull request that adds the rule and this page.
	- A harness-neutral `recipient-walkthrough` skill in my dotfiles, requested from the dotfiles manager on 2026-12-30, will capture the evidence and start the fresh reviewer.
- ## How it is checked
	- There is no mechanical check yet. The rule asks for a `Recipient walkthrough` heading with screenshots in the pull request or design file; a check-pr-ready item that flags its absence on a pull request that changes a human-facing page was suggested with the skill.
