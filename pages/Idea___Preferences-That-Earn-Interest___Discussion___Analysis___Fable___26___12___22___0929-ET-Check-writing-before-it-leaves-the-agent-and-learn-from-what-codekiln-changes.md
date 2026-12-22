author:: [[Anthropic/Model/Claude/5/2/Fable]]
see-also:: [[Idea/Preferences-That-Earn-Interest]], [[Idea/Preferences-That-Earn-Interest/Decision/Approve-Each-Private-Lesson-Before-It-Is-Published]], [[My/AI/Continual-Learning-Policy]], [[My/Pref/Writing]], [[My/Principle/Own-the-System-Around-the-Models]]

- # Check writing before it leaves the agent and learn from what codekiln changes
	- On [[2026-12-22 Tue]] codekiln retired the `codekiln-review` skill and asked for a writing skill that runs before continuous integration (CI) and converges on their style. This page designs that skill, how it learns from codekiln's corrections, how one system serves work and home, and how a lesson from a private area is anonymized before it reaches this public garden.
	- ## Why the review skill was retired
		- codekiln gave two reasons. The skill put CI and a pull request's comment threads in the middle of a job that one agent should finish, perhaps with a second agent reading against it. It also used far too much context.
		- The skill's files show the second cost. Every reviewer started by reading codekiln's rule and preference pages, the skill's checks and its examples: about 40,000 words, counted with `wc -w` at dotfiles commit `9f6a7053`. A pull request could start three reviewers and two writers.
		- The skill left a record worth keeping. A GitHub search on [[2026-12-22 Tue]] for its comment prefix found 257 pull requests: 214 in codekiln's own repositories, most of them public, and 43 at work. [codekiln/dotfiles#1013 Retire the codekiln-review skill](https://github.com/codekiln/dotfiles/issues/1013) removes the skill only after an inventory of those pull requests is saved.
	- ## The agent that writes the text checks it before anyone else sees it
		- The check runs inside the session that wrote the text, at the moment the text is about to leave: a page before its commit, a pull request's title and body before `gh pr create`, a comment before it is posted, a message draft or a Decision page before the agent opens it for codekiln. Nothing is posted to GitHub while the check runs, and CI plays no part.
		- ~~~
		  the agent writes a draft
		          |
		          v
		  a script searches the draft for known words and shapes   (no model)
		          |
		          v
		  a fresh reader marks each sentence that would stop codekiln
		          |
		          v
		  the agent rewrites each marked passage from its point
		          |
		          v
		  a second fresh reader reads the result
		          |
		          v
		  the text leaves the agent, and a script saves the record
		  ~~~
		- **A script searches first.** It runs the word and pattern searches that cost no tokens: the existing `prose:lint` task in codekiln's dotfiles, which builds [[Vale]] rules from [[My/AI/Rule/How to Communicate Effectively With Me/Words and Phrases to Avoid]], plus the searches the retired skill kept in its `references/checks.md`.
		- **A fresh reader marks.** The agent starts a subagent with its own AI engine's subagent tool. The reader receives the draft, a line saying who will read the text, a short reader's brief, and a few of codekiln's past corrections to the same kind of writing. It receives none of the writer's reasoning. It reads each heading alone and each paragraph's first sentence alone, as codekiln does, and returns each sentence that would make codekiln stop, with what that sentence costs the reader.
		- **The reader marks and the writer rewrites.** The retired skill had its reviewer supply the rewrite and its writer paste it. On 2026-09-17 codekiln called one such rewrite "knottier than a pretzel": it kept every clause of the sentence it replaced. Here the writer states the passage's point in one plain sentence and rewrites from that sentence. A writer that disagrees with a mark keeps its sentence and records the reason.
		- **Three readings at most.** A second fresh reader reads the rewritten text as text it has never seen. The check ends at the first reading that marks nothing, or after the third reading. Marks still standing are saved with the record, and the text leaves.
		- **The reader's brief is short.** It holds the questions codekiln's reading asks, such as who acts in this sentence and what this heading claims when read alone, and it fits in about 2,000 words. codekiln's rule pages stay their own statement of what they want; a session already reads them at its start, so the check doesn't load them again.
		- **A script saves the record.** The record holds each version of the draft, each mark, the final text, the kind of writing, the model and the AI engine, and the token count when the engine reports one.
	- ## Each correction by codekiln becomes a record and a test
		- codekiln teaches by reacting to writing, as the tutoring design in [[Idea/Preferences-That-Earn-Interest/Discussion/Analysis/Fable/26/12/15/0622-ET-codekiln-reacts-to-the-writing-and-the-next-draft-gets-better]] describes. They never read or approve a rule. Each reaction is saved word for word, because [[Hatchery/Article/26/12/The-Bitter-Lesson-for-Agent-Memory]] found that searching the raw record beat summaries written in advance.
		- ### Where the corrections come from
			- **The inventory of the retired skill.** For each pull request it holds every comment the skill posted, the writer's reply and resolving commit, and every comment codekiln wrote by hand. A script reads three kinds of case from it:
				- A sentence codekiln marked by hand after the skill had passed it. The reader should mark this sentence.
				- A skill comment or rewrite that codekiln rejected or corrected. The reader should leave this sentence alone, or the writer's rewrite should avoid that fault.
				- A skill comment codekiln never answered. The script counts it as unknown; silence is weak evidence either way.
			- **codekiln's hand-written review comments**, which the page `My/AI/Review/Comment` in their private garden already collects.
			- **Git history.** A script finds lines that an agent's commit wrote and codekiln's own commit later changed.
			- **Corrections in chat.** When codekiln corrects an agent's sentence, the agent runs `writing:mark` with the sentence and codekiln's words, and replies "Marked" before it does anything else. codekiln asked for an acknowledgement within five seconds of noticing a fault.
			- A Neovim key and the local web page from [[Idea/Preferences-That-Earn-Interest/Discussion/Analysis/Fable/26/12/15/0624-ET-Put-the-loop-in-a-local-program-that-any-editor-and-a-web-page-can-call]] come later and write the same records.
		- ### What the system makes from the records
			- **Test cases.** A case holds the text as it stood and the sentences codekiln marked in it. A script keeps the cases in separate groups, as [[Idea/Preferences-That-Earn-Interest/Discussion/Analysis/Fable/26/12/15/0610-ET-Switch-to-a-cheaper-model-when-codekiln-keeps-its-drafts-as-often-for-less]] describes: one group for improving the brief, one for choosing among candidates, and recent ones for the final comparison. A case an agent has studied leaves the final comparison.
			- **The reader's brief.** The strongest model the area allows rewrites the brief from the records. A script scores the new brief on the set-aside cases and keeps it only when the reader finds more of the sentences codekiln marked and marks no more of the sentences codekiln kept. On a tie the shorter brief stays.
			- **A search, when the correction is about a word.** The word joins the list `prose:lint` reads, which is the strongest form the lesson fits under [[My/AI/Continual-Learning-Policy]].
			- **Examples for the reader.** At each check a script finds the few past corrections closest to the draft's kind of writing in the area's own records and hands them to the reader.
		- ### How anyone knows it is working
			- A script reports, for each month and each kind of writing, how often codekiln changed or marked text that had passed the check, and how many tokens each check used.
			- The first score answers the question this design can't settle by reading: does a reader with the short brief find as many of codekiln's marks as a reader that loads every rule page? The brief shrinks, or grows, by that score.
			- A cheaper model takes over the reader's job for a kind of writing when it scores as well on the set-aside cases, per [[My/Principle/Own-the-System-Around-the-Models]].
	- ## One program serves work and home, and each area keeps its own records
		- **The program and the skill are shared.** The check is a set of `writing:` [[mise]] tasks and one skill in codekiln's dotfiles. chezmoi carries them to every machine, and [[rulesync]] writes the skill for every AI engine. The tasks take text and return text, so a colleague can later run them with no Git repository, Neovim or tmux.
		- **An area is a name, a folder for records, the model providers it allows and an optional expiry.** The script works out the area from the repository the text belongs to. Three areas exist at the start:
			- **Work**: records stay in a folder of the private work garden's repository that its site never publishes.
			- **Home**: records stay in a data folder of codekiln's private home garden.
			- **Public**: text and comments that are already public, such as a pull request in a public repository. Its records sit in the home folder, marked public.
		- A narrower area, such as a production incident whose records expire, is a fourth entry in the same list when codekiln needs one.
		- **The reader runs where the writer runs.** It is a subagent of the AI engine already working in that repository, so text from an area reaches only a provider that area already uses.
		- **What every area reads.** The program, the skill, the reader's brief built from public records, and codekiln's public rule and preference pages reach every machine. A reader at work also gets examples from the work records, and a reader at home gets examples from the home records.
		- **What crosses.** Every area reads public material. No record is copied between work and home. A lesson leaves a private area in one form only: the anonymized lesson below.
		- Most lessons need no crossing. Four of every five pull requests in the retired skill's history are in codekiln's own repositories, and codekiln said on 2026-09-13 that most comments they give agents at work are the kind they give at home. A model that writes a sentence whose subject cannot act does so in public too, and the public records learn the fault there.
	- ## A lesson leaves a private area only as an invented example
		- A script proposes a lesson for publication when a private area's records show a fault several times and the public records hold no case of it.
		- ### What the lesson keeps
			- The class of fault, in plain words, such as "a heading that names its file as 'the file'".
			- An invented pair, a weak sentence and a good one, on an unrelated subject, that reproduces the fault.
			- codekiln's own words about the fault, where they speak about writing. A name inside them becomes a bracketed kind, as "[that vendor]" does on [[My/AI/Rule/Fix-the-Class-Not-the-Instance]].
			- The kind of writing, the rule page the fault rests on, and the date.
		- ### What the lesson leaves behind
			- The sentence codekiln corrected, the text around it, and any rewrite of it. Blanking the names in a real sentence still leaves its structure and its facts, which a colleague could recognize. This departs from the retired skill, whose script blanked names and kept the sentence.
			- The names of people, teams, repositories, organizations, products, courses and customers.
			- Ticket keys, pull request numbers, links, hostnames, file paths, code identifiers and session names.
		- ### Who checks it, in this order, inside the private area
			- **A script.** It refuses a lesson that contains a name from the area's own lists: the repository owners and names under [[ghq/root]], the people, product and course pages of the area's garden, ticket key patterns, links and email addresses. It also refuses a lesson that shares a run of six or more words with any record in the area. The script ships with the dotfiles; the lists stay in the area.
			- **A fresh agent in that area.** It reads only the lesson and tries to name the project, person or customer the lesson came from. The lesson fails if the agent names any.
			- **codekiln**, if they choose to: [[Idea/Preferences-That-Earn-Interest/Decision/Approve-Each-Private-Lesson-Before-It-Is-Published]] asks whether they approve each lesson's exact text or let the two checks above publish it.
		- A script copies only the text that passed into a worktree of this garden. If the text changes afterwards, every check runs again. A public pull request is readable the moment its branch is pushed, so every check finishes before the push, as [[Idea/Preferences-That-Earn-Interest/Discussion/Analysis/Fable/26/12/15/0601-ET-Approve-a-rule-inside-its-private-area-before-any-copy-leaves]] established.
		- The script has its own test: invented records with planted names, links and ticket keys, which it must refuse.
	- ## What to build first
		- 1. A script turns the inventory and `My/AI/Review/Comment` into records and test cases, and reports how many pull requests carry a hand-written comment by codekiln.
		- 2. An agent writes the first reader's brief from codekiln's rule pages and the public cases. A script scores a reader with the brief against a reader with every rule page.
		- 3. An [[OpenSpec]] change in the dotfiles adds the skill and the `writing:check`, `writing:mark` and `writing:record` tasks. It replaces the unbuilt `review-learning-and-drafting` change there, which planned a `codekiln-write` skill around the retired reviewer.
		- 4. The lesson script and its test follow codekiln's answer on [[Idea/Preferences-That-Earn-Interest/Decision/Approve-Each-Private-Lesson-Before-It-Is-Published]].
		- The Neovim keys, the web page and the switch to cheaper models come after the first score exists.
	- ## What it costs codekiln
		- One decision, linked above. After that, codekiln reacts to writing as they already do, and no queue waits for them.
