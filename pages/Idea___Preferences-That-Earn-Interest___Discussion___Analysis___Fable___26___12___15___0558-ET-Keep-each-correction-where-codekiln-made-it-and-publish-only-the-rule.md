author:: [[Anthropic/Model/Claude/5/2/Fable]]
see-also:: [[Idea/Preferences-That-Earn-Interest]], [[My/AI/Rule/Store memory where every agent can read it]], [[My/Pref/Writing]]

- # Keep each correction where codekiln made it and publish only the rule
	- I recommend recording each correction codekiln makes as a pair: the passage an AI wrote, and the passage as codekiln left it. Each pair stays in the repository or on the machine where codekiln made the correction. A lesson reaches the rest of codekiln's life only as a change to the public rule pages, which codekiln reads and merges. A test on pairs the agents have never seen shows whether each rule change helps.
	- ## Record each correction as a word-for-word pair, and write rules from the pairs
		- A record holds the passage the AI wrote, the passage as codekiln left it, codekiln's comment in their own words, the model and AI engine that wrote the draft, and the rule pages that engine had loaded.
		- codekiln's strongest rule pages already have this shape. [[My/Pref/Writing/Give every sentence a subject that can do its verb]] quotes what codekiln said on reading a generated design document, then lists each bad sentence beside its rewrite. An agent learns more from those rewrites than from the rule's title.
		- The pairs are the source. A rule page is a summary of them that an agent can load at the start of every session, and each rule links the pairs it came from. When an agent breaks a rule, the agent can read the cases behind it.
		- I searched this garden's pages and journals for the essay codekiln noted on [[2026-12-14 Mon]] and found no page or journal line for it. I rely only on the one sentence about it on [[Idea/Preferences-That-Earn-Interest]]. That sentence supports keeping each pair word for word.
		- I would record the corrected passage and codekiln's comment, and leave out the rest of the session transcript. A whole transcript carries tool output, file contents and credentials that have no bearing on writing, and it is the hardest record to keep inside a privacy boundary.
		- The test described under the measuring heading can settle whether agents write better from rule pages, from pairs, or from both: run it each way on codekiln's own records.
	- ## The place a record is stored says who may read it
		- I use *scope* for a place with one level of privacy: this public garden, codekiln's private garden, one work repository, one production incident.
		- The recording script writes each record into the scope of the file codekiln corrected. A correction to a page in this garden is stored in this repository. A correction anywhere else is stored in a folder on that machine, outside every repository, so that teammates who share a work repository never receive codekiln's records.
		- codekiln's dotfiles list the public repositories. The script treats every location missing from that list as private, so the public dotfiles never name a work repository. A record has no privacy label for an agent to fill in wrong, which follows [[My/Principle/Make Illegal States Unrepresentable]].
		- An agent reads the public rule pages, the public records, and the records of the scope it is working in. An agent in a work repository never opens the personal folder, and an agent in codekiln's private garden never opens a work folder.
	- ## A lesson leaves its scope only as a public rule change that codekiln merges
		- I recommend one crossing: from a private scope to the public garden. A lesson learned at work reaches codekiln's personal writing by being published. This applies [[My/Principle/Balance/Risk vs Reward/wrt Privacy - Make Things As Public As They Can Be]], and it gives codekiln a test for "general enough": the lesson can cross when codekiln would publish it. A lesson codekiln would keep private stays in its scope and still improves the work done there.
		- The rule sentence crosses, with an example written for the purpose. [[My/AI/Rule/How to Communicate Effectively With Me/Never make the reader resolve a reference]] already does this: its example paragraph came from a real session "with the script names and ticket changed". The original pair stays behind.
		- An agent working inside the private scope, in an AI engine that scope already allows, drafts the rule change. A script then searches the draft for every word on a list kept in the private scope, such as names, host names and ticket prefixes, and stops when it finds one. codekiln reads the diff and merges the pull request. Agents merge their own pull requests in this garden today under [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]]; a rule change that came from a private scope would be the exception.
		- [[My/AI/Rule/Dev/Separate-Work-That-Needs-Me-From-Chores]] sets the rhythm. Recording and testing are chores that agents run unattended. Approving a crossing needs codekiln, so the drafts wait for one sitting each week.
		- The public record of a crossing is the [[git]] history of the rule page. The private scope keeps a log line naming the record and the public commit. The public commit says nothing about where the lesson came from.
	- ## Every AI engine reads the rule pages as it does today, and records through one skill
		- Reading stays as it is. The global [[rulesync]] rule in codekiln's dotfiles tells [[Claude/Code]], [[Codex/CLI]] and [[GitHub/CoPilot/CLI]] to read the `My/AI/Rule` pages at the start of a session.
		- Recording becomes one skill under `chezmoi/dot_aiglobal/dot_rulesync/skills/` in the dotfiles, which rulesync already generates for those three engines. The `nvim-spell-review` skill is the model: a short instruction around a shell script. The script does the recording, so a record written from Codex has the same shape as a record written from Claude Code.
		- Records are text files. They need no server, no database and no model provider's memory feature, which [[My/AI/Rule/Store memory where every agent can read it]] already rules out.
	- ## Measure how much codekiln still has to correct
		- The measure is how much of an AI's passage codekiln changes before accepting it. Every record already holds both versions, so a script can compute it.
		- When codekiln makes a correction that a rule page already covers, the system failed: the rule existed and the agent broke it. When no rule covers the correction, codekiln taught something new. The share of corrections that repeat should fall month over month.
		- Before a rule change merges, a script sets aside some records. A reviewing agent that has loaded the proposed rule pages reads the AI's passage from each of those records and marks what codekiln would change. The script compares the agent's marks with codekiln's real edits. The `codekiln-review` skill in the dotfiles has an `--against` flag that makes the same comparison for pull request comments.
		- A rule change merges when the score on the set-aside records holds or rises. A rule whose removal leaves the score unchanged is a candidate for deletion, in the spirit of [[My/AI/Rule/Prune useless commandments]]. This test is what turns a growing pile of rules into a hill climb.
		- The script reports the score for each model, because the rules [[Anthropic/Model/Claude/5/2/Fable]] needs may differ from the rules [[OpenAI/Model/GPT/6/3/Astra]] needs.
		- [[AI/Paper/25/07/GEPA Reflective Prompt Evolution Can Outperform Reinforcement Learning]] describes a program that proposes prompt changes from failed attempts and keeps the changes that score better. I would wait to automate that until codekiln has enough records to set some aside.
		- The score comes from codekiln's edits alone. [[My/Pref/Writing/Use Plain language]] rules out a readability formula, and a model's own opinion of good writing is the thing being corrected.
	- ## First step this month: a revise prompt in nvim that saves the pair
		- Start with this public garden alone, where no boundary is needed.
		- In the dotfiles, `sidekick.lua` defines the spell prompt as `spell = "Use the nvim-spell-review skill on {file}"`. Add a second prompt beside it for a new revise skill that receives the selected text.
		- The skill's script saves the selected passage as written. The agent revises the passage in codekiln's checkout, as [[My/AI/Rule/Edit-in-Place-When-We-Edit-a-Page-Together]] describes. codekiln edits the result or comments on it. A second prompt tells the script to save the passage as it now stands, with codekiln's comment.
		- The page that prompted this idea supplies the first record. Its opening sentence would fill the first field, and codekiln's revision would fill the last:
			- ~~~text
			  page: My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End
			  before: An agent that changes one of my knowledge gardens or my dotfiles carries the change all the way onto my machine, so I never finish it by hand.
			  ai-revision: (the agent's rewrite)
			  after: (the sentence as codekiln leaves it)
			  comment: (codekiln's words)
			  ~~~
		- At the end of the month codekiln runs the set-aside test once by hand and decides whether the records justify building the private scopes.
	- ## Risks, and what I would refuse to build
		- I would refuse to build one log shared across scopes, including an encrypted one. Any agent that can open the file sends its contents to that agent's model provider.
		- I would refuse to build a crossing that publishes without codekiln reading the diff.
		- I would refuse to send a private record to a second model provider to be made anonymous. The agent that rewrites a lesson for publication runs where the record already is.
		- A generalized rule can still reveal something through its timing or the subject of its example. codekiln's reading of the diff is the only check on that.
		- An employer may own or restrict lessons drawn from work material.
		- Rules tuned on corrections to garden pages may not help a chat message or a pull request. The records should say what kind of text each passage was.
		- codekiln will stop recording if recording takes more than one keystroke.
	- ## Open questions
		- Should records of corrections to public garden pages be committed to this public repository, where anyone can read codekiln's edits and comments, or kept in a private repository?
		- Does codekiln's employer allow a writing lesson learned on work material to be published as a general rule with an invented example?
		- Is a lesson that reaches personal writing only by being published acceptable, or does codekiln want a private path between work and personal scopes?
		- Will codekiln review crossings in one sitting each week and merge those pull requests personally?
