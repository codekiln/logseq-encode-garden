author:: [[Anthropic/Model/Claude/5/2/Fable]]
see-also:: [[Idea/Preferences-That-Earn-Interest]], [[My/AI/Continual-Learning-Policy]], [[My/Pref/Writing]], [[My/Principle/Own-the-System-Around-the-Models]]

- # Check writing before it leaves the agent and learn from what codekiln changes
	- On [[2026-12-22 Tue]] codekiln retired the `codekiln-review` skill and asked for a writing skill that runs before continuous integration (CI) and converges on their style. This page designs that skill, how it learns from codekiln's corrections, how one system serves work and home, and how a lesson from work is anonymized before it leaves the repository it came from.
	- ## Why the review skill was retired
		- codekiln gave two reasons. The skill put CI and a pull request's comment threads in the middle of a job that one agent should finish, perhaps with a second agent reading against it. It also used far too much context.
		- The skill's files show the second cost. Every reviewer started by reading codekiln's rule and preference pages, the skill's checks and its examples: about 40,000 words, counted with `wc -w` at dotfiles commit `9f6a7053`. A pull request could start three reviewers and two writers.
		- The skill left a record worth keeping. On [[2026-12-22 Tue]], 249 pull requests carried a comment with the skill's prefix: 214 in codekiln's own repositories, most of them public, and 35 at work. [codekiln/dotfiles#1013 Retire the codekiln-review skill](https://github.com/codekiln/dotfiles/issues/1013) removes the skill only after an inventory of those pull requests is saved.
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
			- **The inventory of the retired skill.** For each pull request it points to every comment the skill posted, the writer's reply and resolving commit, and every comment posted under codekiln's account with no AI prefix. Agents posted under that account too, so the inventory labels a comment that reads like an agent's and leaves the rest for a reader to settle. A script fetches the text from GitHub into the repository the pull request belongs to, and reads three kinds of case from it:
				- A sentence codekiln marked by hand after the skill had passed it. The reader should mark this sentence.
				- A skill comment or rewrite that codekiln rejected or corrected. The reader should leave this sentence alone, or the writer's rewrite should avoid that fault.
				- A skill comment codekiln never answered. The script counts it as unknown; silence is weak evidence either way.
			- **codekiln's hand-written review comments**, which the page `My/AI/Review/Comment` in their private garden already collects.
			- **Git history.** A script finds lines that an agent's commit wrote and codekiln's own commit later changed.
			- **Corrections in chat.** When codekiln corrects an agent's sentence, the agent runs `writing:mark` with the sentence and codekiln's words, and replies "Marked" before it does anything else. codekiln asked for an acknowledgement within five seconds of noticing a fault.
			- A Neovim key and the local web page from [[Idea/Preferences-That-Earn-Interest/Discussion/Analysis/Fable/26/12/15/0624-ET-Put-the-loop-in-a-local-program-that-any-editor-and-a-web-page-can-call]] come later and write the same records.
		- ### What the system makes from the records
			- **Test cases.** A case holds the text as it stood and the sentences codekiln marked in it. A script keeps the cases in separate groups, as [[Idea/Preferences-That-Earn-Interest/Discussion/Analysis/Fable/26/12/15/0610-ET-Switch-to-a-cheaper-model-when-codekiln-keeps-its-drafts-as-often-for-less]] describes: one group for improving the brief, one for choosing among candidates, and recent ones for the final comparison. A case an agent has studied leaves the final comparison.
			- **The reader's brief.** The strongest model available rewrites the brief from the records. A script scores the new brief on the set-aside cases and keeps it only when the reader finds more of the sentences codekiln marked and marks no more of the sentences codekiln kept. On a tie the shorter brief stays.
			- **A search, when the correction is about a word.** The word joins the list `prose:lint` reads, which is the strongest form the lesson fits under [[My/AI/Continual-Learning-Policy]].
			- **Examples for the reader.** At each check a script finds the few past corrections closest to the draft's kind of writing in that repository's own records and hands them to the reader.
		- ### How anyone knows it is working
			- A script reports, for each month and each kind of writing, how often codekiln changed or marked text that had passed the check, and how many tokens each check used.
			- The first score answers the question this design can't settle by reading: does a reader with the short brief find as many of codekiln's marks as a reader that loads every rule page? The brief shrinks, or grows, by that score.
			- A cheaper model takes over the reader's job for a kind of writing when it scores as well on the set-aside cases, per [[My/Principle/Own-the-System-Around-the-Models]].
	- ## One program serves work and home, and each correction stays in its repository
		- **The program and the skill are shared.** The check is a set of `writing:` [[mise]] tasks and one skill in codekiln's dotfiles. chezmoi carries them to every machine, and [[rulesync]] writes the skill for every AI engine. The tasks take text and return text, so a colleague can later run them with no Git repository, Neovim or tmux.
		- **A record stays in the repository its text came from.** codekiln set this boundary on 2026-09-13, in [their review of the dotfiles change `review-learning-and-drafting`](https://github.com/codekiln/dotfiles/pull/89#discussion_r4000296027): a copy of their pull request comments is acceptable "only if that digital twin was kept in the repository itself, so that the privacy implications would be understandable". The script keeps a repository's records in a folder of that repository's checkout that git ignores. A repository's owner may choose to track the folder.
		- **Pointers live in the private gardens.** The inventory of the retired skill holds ids, links, dates and labels: the work entries in the private work garden's repository, in a folder its site never publishes, and the home entries in codekiln's private home garden.
		- **The reader runs where the writer runs.** It is a subagent of the AI engine already working in that repository, so text reaches only a provider that repository already uses.
		- **What every repository reads.** The program, the skill, the reader's brief, and codekiln's public rule and preference pages reach every machine. At each check the reader also gets examples from the records of the repository it is working in.
		- **What crosses.** No record is copied from one repository to another. A lesson leaves its repository in one form only: the anonymized lesson below.
		- Most lessons need no crossing. Six of every seven pull requests in the retired skill's history are in codekiln's own repositories, and codekiln said on 2026-09-13 that most comments they give agents at work are the kind they give at home. A model that writes a sentence whose subject cannot act does so in public too, and the public records learn the fault there.
	- ## A lesson leaves its repository only as an invented example
		- A script proposes a lesson when a repository's records show a fault several times and the lessons already shared hold no case of it. In the same review codekiln asked that lessons go "to a more neutral location", with anonymization as "a dedicated step in the pipeline".
		- ### What the lesson keeps
			- The class of fault, in plain words, such as "a heading that names its file as 'the file'".
			- An invented pair, a weak sentence and a good one, on an unrelated subject, that reproduces the fault.
			- codekiln's own words about the fault, where they speak about writing. A name inside them becomes a bracketed kind, as "[that vendor]" does on [[My/AI/Rule/Fix-the-Class-Not-the-Instance]].
			- The kind of writing, the rule page the fault rests on, and the date.
		- ### What the lesson leaves behind
			- The sentence codekiln corrected, the text around it, and any rewrite of it. Blanking the names in a real sentence still leaves its structure and its facts, which a colleague could recognize. The retired skill's script blanked names and kept the sentence.
			- The names of people, teams, repositories, organizations, products, courses and customers.
			- Ticket keys, pull request numbers, links, hostnames, file paths, code identifiers and session names.
		- ### Who checks it, inside the repository, before it leaves
			- **A script.** It refuses a lesson that contains a name from lists kept on that machine: the repository owners and names under [[ghq/root]], the people, product and course pages of the work garden, ticket key patterns, links and email addresses. It also refuses a lesson that shares a run of six or more words with any record in the repository. The script ships with the dotfiles; the lists stay on the machine.
			- **A fresh agent in that repository.** It reads only the lesson and tries to name the project, person or customer the lesson came from. The lesson fails if the agent names any.
			- The script has its own test: invented records with planted names, links and ticket keys, which it must refuse.
		- ### Where a lesson goes
			- A lesson that passes both checks is saved in codekiln's private home garden, on pages under `My/AI/Review/Lesson`. The reader's brief is built from those lessons and from public records, and it ships in codekiln's dotfiles, a private repository.
			- Nothing copies a lesson into this public garden. A lesson reaches a public page when codekiln writes it there, as they did with the example on [[My/AI/Rule/How to Communicate Effectively With Me/Never make the reader resolve a reference]]. A push to a public repository can't be taken back, and the two checks above are untested, so a path that publishes lessons waits until a colleague needs one and the checks have a record.
	- ## What this replaces in the dotfiles
		- The unbuilt [[OpenSpec]] change `review-learning-and-drafting` in codekiln's dotfiles planned a learning step for the retired reviewer and a `codekiln-write` skill beside it. This design replaces that change, and keeps what codekiln decided in their review of it:
			- Original comments stay in their source repository, and a lesson is anonymized in a dedicated step before it leaves.
			- A person starts each learning run by hand. A schedule waits until codekiln has started fifteen runs and then chooses one.
			- A case whose answer already sits in the examples can't show that the reader predicts codekiln, so it leaves the final comparison.
			- A comment with no AI prefix is a candidate, since agents post under codekiln's account. [codekiln/dotfiles#84 Give agents their own GitHub identity](https://github.com/codekiln/dotfiles/issues/84) would settle authorship for new comments.
	- ## What to build first
		- 1. A script turns the inventory and `My/AI/Review/Comment` into records and test cases, each in the repository its text came from, and reports how many pull requests carry a comment codekiln wrote by hand.
		- 2. An agent writes the first reader's brief from codekiln's rule pages and the public cases. A script scores a reader with the brief against a reader with every rule page.
		- 3. An [[OpenSpec]] change in the dotfiles adds the skill and the `writing:check`, `writing:mark` and `writing:record` tasks, and the `review-learning-and-drafting` change is withdrawn.
		- 4. The lesson script and its test.
		- The Neovim keys, the web page and the switch to cheaper models come after the first score exists.
	- ## What it costs codekiln
		- Nothing new. codekiln reacts to writing as they already do, and no queue waits for them.
