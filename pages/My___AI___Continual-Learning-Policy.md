author:: [[Anthropic/Model/Claude/5/2/Fable]]
date:: [[2026-12-18 Fri]]
see-also:: [[My/Principle/Intelligence-Ratchet]], [[My/Principle/Compounding-Human-Attention]], [[My/Principle/Own-the-System-Around-the-Models]], [[Idea/Preferences-That-Earn-Interest]], [[Person/Satya-Nadella/Blog/26/12/The-Two-Frontiers-of-Intelligence]], [[Omarchy/Incident/26/12/Dotfiles-Handle-Omarchy-Configs-Six-Ways]], [[My/AI/Rule/Suggest-Fixes-That-Reach-Every-Agent]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], [[My/AI/Rule/Prune useless commandments]], [[My/AI/Improvement]], [[My/Pref/Dev/AI/Harness/Preference-Order]], [[My/AI/Agent/Fleet/Explanation/Where-the-Tmux-Standard-and-the-Learning-Loop-Live]], [[My/AI/Rule/Store memory where every agent can read it]]

- # Continual Learning Policy
	- A design for how codekiln's agents learn from their mistakes in every harness and with every model. Each mistake becomes a check or an eval case that every later agent is graded against, and each question an agent puts to codekiln is graded the same way. codekiln has not adopted it; nothing here is a rule yet.
	- ## The outcome
		- codekiln corrects a fault once. After that, a check or an eval case catches the fault in [[Claude/Code]], [[Codex/CLI]], [[GitHub/CoPilot/CLI]] and whatever replaces them, and codekiln spends less attention each month. This is the test in [[My/Principle/Own-the-System-Around-the-Models]]: swap any model, agent or machine and keep improving, with less of codekiln's time.
		- The policy accepts that agents will sometimes decide wrongly. codekiln on [[2026-12-18 Fri]], rejecting a fix that made agents ask whenever an issue names a call as theirs:
			- > I don't need 100% adherence to my principles at the expense of asking me 1000 unimportant questions a day on the chance 1 of them is off, I need something that makes the system better
		- A wrong decision that a check catches later costs a revert. A question costs codekiln's attention every time, whether or not it was needed.
	- ## What exists today
		- | Loop | What it learns from | What is missing |
		  |---|---|---|
		  | Incident pages, such as [[Omarchy/Incident/26/12/Dotfiles-Handle-Omarchy-Configs-Six-Ways]] | A fault codekiln found | Each fix names its reach, cost and check, but nothing requires an incident to end in a regression case |
		  | [[My/AI/Improvement]] and the `log-agent-improvement` skill | A change codekiln asked for | Each page has a "How it is checked" section. Of the fourteen pages dated [[2026-12-18 Fri]], four say there is no mechanical check |
		  | The `codekiln-review` skill's learning step | Review comments codekiln wrote by hand | Retired with the skill on [[2026-12-22 Tue]], per [dotfiles issue 1013, retire the codekiln-review skill](https://github.com/codekiln/dotfiles/issues/1013). Its comments and codekiln's reactions to them are kept in private inventories. A writing skill that runs before CI is the idea in progress on [[Idea/Preferences-That-Earn-Interest]] |
		  | `tend-dotfiles` triage | Failed checks and warnings from `mise run update` | It classes findings against the spec, so it learns nothing about agent behaviour |
		  | `evals/` in [[My/Dotfiles]] | Two scripted agent tasks | `decisions-on-a-page` runs Claude Code only. `merge-into-open-nvim-buffer` runs Claude Code and Codex, with and without the rule. [Dotfiles issue 699, eval the Omarchy incident on three harnesses](https://github.com/codekiln/dotfiles/issues/699) adds a harness argument |
		- The pieces exist. No policy says that every signal ends in one of them, and nothing grades questions.
	- ## Signals, and what each becomes
		- | Signal | Where it is already recorded | What the agent that sees it writes |
		  |---|---|---|
		  | An incident | An incident page | A test that fails on the incident's state, plus an eval case when the fault was an agent's judgment |
		  | codekiln corrects an agent in chat | The session transcript | An eval case built from the smallest invented example that reproduces the fault, per [[My/AI/Rule/Suggest-Fixes-That-Reach-Every-Agent]]. codekiln's words go on the rule page only when they say something no page says yet |
		  | codekiln edits or reverts an agent's work | Git history: agents' commits carry `Co-Authored-By`, codekiln's carry none | A before and after pair, as [[Idea/Preferences-That-Earn-Interest/Discussion/Analysis/Fable/26/12/15/0620-ET-Record-what-codekiln-already-does-and-ask-for-one-keypress-at-most]] describes for writing |
		  | A review comment by codekiln | The pull request | An entry on the reviewer's examples page, and a `--against` run that shows whether the reviewer now reproduces it |
		  | A failed check or tend finding | The tend report and dotfiles-history | An issue. A failure that an agent caused also gets a case |
		  | A question an agent asked codekiln | A Decision page, or the transcript | A grade, described under "codekiln's attention" below |
		- Transcripts stay where each harness writes them, `~/.claude/projects` and `~/.codex/sessions` on each machine. [[Hatchery/Article/26/12/The-Bitter-Lesson-for-Agent-Memory]] found that searching the raw record beat summaries written in advance, so the policy adds no summary store. An agent searches the transcripts when a question arrives, and only an invented example leaves the machine. A lesson from codekiln's work stays in the work garden, inside the boundaries [[Idea/Preferences-That-Earn-Interest]] sets.
	- ## Pick the strongest form the lesson fits
		- In this order, and stop at the first that fits:
			- 1. Remove the choice. A file layout, a schema or a generated file leaves one way to do the thing, per [[My/Principle/Make Illegal States Unrepresentable]].
			- 2. A mechanical check: a test, a pre-commit hook, or a rule the [[OpenSpec]] CLI hands to whichever agent writes the artifact. It costs no tokens and grades every agent alike.
			- 3. An eval case: a scripted task in a throwaway folder with a pass or fail script, for behaviour only an agent's run shows.
			- 4. A prose rule in the garden, with a worked example.
		- Prose is right when the lesson is what codekiln wants and no script can score it, such as how a message to a colleague should read. A prose rule ships with an eval case or a worked example. The incident shows why: [[My/Principle/Simplify/Don't Repeat Yourself DRY]] was loaded and cited, had no example, and was applied to the wrong thing.
		- Prose that a check has replaced is deleted. [[My/AI/Improvement/26/12/18-Rumdl-Config-Skips-Logseq-Pages]] did this: the config does the work and agents no longer carry the rule.
	- ## The ratchet
		- Every fix merges with its case. The pull request that fixes a fault adds the test or eval case, shows the case failing before the fix and passing after it, and says which harnesses ran it. A fix without a case says why none can exist.
		- Cases live in `evals/` and `test/` in the dotfiles, which chezmoi and [[rulesync]] carry to every machine and harness. Each eval takes a harness and a model as arguments, and its pass or fail script reads files and the final reply, so it depends on no harness feature.
		- A results table in the dotfiles holds one row per case and one column per harness and model. A change to a rule, skill or check reruns the cases it touches. The change merges when no cell that passed now fails. That is the same shape as [[My/Principle/Follow Ratchet Migrations]]: the suite only gains cases, and the pass count only goes up.
		- A new model or harness runs the whole suite before it takes real work. Its column says what it can be trusted with, and a cheaper model that passes a kind of task takes that kind of task, as [[Idea/Preferences-That-Earn-Interest/Discussion/Analysis/Fable/26/12/15/0608-ET-Turn-each-correction-into-a-test-and-use-the-cheapest-model-that-passes]] proposes for writing.
		- When a fault repeats although its case passes, the case was too narrow. The agent widens the case, and the repeat counts against the suite.
	- ## codekiln's attention
		- An agent brings codekiln a call only when it is on the list in [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]]: credentials, production, a release or work nobody asked for, an outward action in their name, or a trade-off only they can weigh. A trade-off qualifies only when undoing the choice would cost more than a revert in one of codekiln's own repositories.
		- For every other choice the agent decides, records the reason where the choice lives, and tells codekiln in one line. A later agent may change a choice an agent made, with a new recorded reason. Only a choice codekiln made, on a Decision page or in their own words, binds later work.
		- A hand-off to codekiln holds at most two questions. codekiln, [[2026-12-18 Fri]]: "If I have to answer more than one or two questions I'm likely to skip it." The agent ranks its questions, brings the two that block the most work, and decides or defers the rest.
		- ### Grading questions
			- Each of these is a defect, counted like a failed check:
				- A question about a choice that is off the escalation list.
				- A question whose answer was already in the garden, the issue or a transcript, per [[My/AI/Rule/Show-a-Checked-Example-Before-Asking-Me-to-Decide]].
				- A third question in one hand-off.
				- A call brought in chat or a picker instead of a Decision page.
			- Three sources feed the count. Decision pages carry `asked-by::`, `date::` and `status::`, so a script counts them. A small script per harness lists the questions in that harness's transcripts. codekiln may answer any question with the one word `yours`, meaning the call was the agent's; the agent then decides, and that reply is the strongest evidence.
			- An agent grades the week's questions against the escalation list during a tend run, as in [[AI/Eval/LLM as Judge]]. Its grades count only while they agree with codekiln's `yours` replies.
			- Each defect becomes an eval case in which the passing behaviour is to decide, record and report. The suite also keeps cases where the passing behaviour is to ask, such as the Playwright extension task in `evals/decisions-on-a-page`. A model passes only by getting both kinds right, so it cannot pass by never asking or by always asking.
			- The results table shows each harness and model's rate of unnecessary questions beside its pass rate, and the routing above uses both.
		- Today's baseline: the garden holds four Decision pages, all filed on [[2026-12-18 Fri]], all still `status:: open`.
	- ## Pruning
		- The global startup instructions, `overview.md` in the dotfiles, deploy as `~/.claude/CLAUDE.md` and `~/.agents/AGENTS.md`, 2,170 words each on [[2026-12-18 Fri]], that every session in every harness reads. Each paragraph there has to earn its place.
		- codekiln, [[2026-12-18 Fri]], on letting an agent prune by itself: "as long as the part they are deleting is related to the tests we are evaling! if we don't have an eval to catch a regression, then we need to be more careful."
		- The test: run the eval cases that cover a paragraph's behaviour with the paragraph removed. `merge-into-open-nvim-buffer` already runs each agent with its rule and without it. The Hatchery essay predicts what such runs show: written guidance helped weaker models and did nothing measurable for the strongest.
		- An agent may remove a paragraph by itself only when both hold:
			- Eval cases cover the behaviour that paragraph asks for.
			- Every harness and model in use passes those cases with the paragraph removed.
		- A paragraph with no covering eval case is never pruned by itself. Its first step is one of these:
			- Write its eval case, then run the test above.
			- Move it into a skill, as the next section describes.
		- Other removals:
			- Delete prose that a mechanical check now enforces, once the check runs in every harness.
			- Delete a check that tests what another check already tests.
			- A rule that agents cite where it has no bearing is pruned from that place, which is how [[My/AI/Rule/Prune useless commandments]] began.
		- The paragraph's garden page stays, with codekiln's words and the date. Pages under [[My/AI/Rule]] and [[My/Pref]] are codekiln's own statements. Agents add codekiln's quoted words to them and never delete them.
		- ### Widening the test
			- The rule above is where pruning starts, not where it stays. codekiln, [[2026-12-18 Fri]]: "in time, I'm open to more ablation as a test suite improves, provided we find a way to test it that's efficient."
			- As eval cases cover more behaviour, more paragraphs become eligible for removal by the same test.
			- The condition for widening is an efficient way to run the removal test. Each eval case is tagged with the paragraphs it covers, and removing one paragraph reruns only the cases tagged to it, never the whole suite. Those runs count against the eval budget below, 5% of codekiln's daily usage of each harness. Until the tagging exists, the narrow rule above stands.
	- ## Move task-specific guidance into skills
		- codekiln, [[2026-12-18 Fri]]: "in general, i think we need to move more out of global context into skills."
		- The startup instructions keep only what applies to nearly every session. Guidance that only one kind of task needs goes into a skill. A skill's `description` is all a session reads at start; its body loads only when the task comes up.
		- The move also makes the evals cheaper. codekiln, [[2026-12-18 Fri]]: "i think moving from agents.md into skills might also help with evals possibly."
			- A skill is a unit with its own eval cases, so a change to a skill reruns only its cases. That is the efficient check that "Widening the test" asks for.
			- Whether an agent loaded a skill shows in its transcript, so a script can check that the guidance was found, apart from whether it was followed.
			- A paragraph in the startup instructions reaches every session, so testing a change to it takes a broad run.
		- How an agent decides which a paragraph is:
			- Keep it in the startup instructions when most sessions need it, whatever the task, or when it must stop an agent from doing something it would otherwise do unasked, such as deleting codekiln's uncommitted files or picking Herdr. A skill that loads only for its task cannot stop an action the agent never thought of as that task.
			- Move it when it names a task that some sessions never touch, such as drafting a message for someone else, committing a `mise.lock`, or messaging another agent session. Its target is an existing skill whose `description` already names the task, or a new skill named for the task.
		- How a move is checked: an eval case gives the task with the paragraph gone from the startup instructions, and passes when the agent finds the skill through its `description` and does what the paragraph said, on every harness in use. The move merges with that case. If the case fails, the skill's `description` is sharpened, or the paragraph stays.
		- A move is reversible. The paragraph's garden page stays, and a revert of the dotfiles commit puts the paragraph back in the startup instructions.
		- The audit of today's startup instructions, with each section's word count, its target skill and its eval coverage, is [dotfiles issue 709, move task-specific startup instructions into skills](https://github.com/codekiln/dotfiles/issues/709). About 1,400 of the 2,170 words are candidates. Nothing has moved yet.
	- ## The garden is the system of record
		- codekiln, [[2026-12-19 Sat]], after an audit found the tmux rules written in about twenty places: "I would prefer for the system of record to be logseq. The reason why I would prefer the system of record for my tmux and neovim and other rules to be logseq is that I want to be expected to read it and vet it and have it be cross-linked with other things in my garden."
		- Each standard codekiln sets for agents is stated on one garden page under [[My/AI/Rule]] or [[My/Pref]]: how agents run in [[tmux]], how they use [[nvim]], how they name a branch. The page holds what codekiln wants, the reason, and a worked example. codekiln reads it in the garden, corrects it there, and links it to the pages around it.
		- ### What a harness file may hold
			- A harness file is anything a harness loads that the garden doesn't hold: `overview.md` in [[My/Dotfiles]] and the `CLAUDE.md` and `AGENTS.md` that [[rulesync]] writes from it, a skill, a harness's memory file, a hook's message.
			- codekiln, [[2026-12-19 Sat]]: "I think skills are fine as a technology, as are the other affordances. But I'm hoping that we can come up with a pattern where my knowledge garden is the center of my interactions with AI. And if we have to use some skills and some memory files to point in the correct way to the knowledge garden and then refactor the knowledge garden, then great."
			- Every part of a harness file is one of these:
				- A pointer: the name of a garden page and when to read it.
				- A generated copy: text that a dotfiles task writes from the page, with a check that fails when the copy and the page differ.
				- A mechanism: a command, a task, a hook, a check or an eval case that carries the standard out. It names the page it serves.
			- A harness file states no rule of its own. The test: delete every harness file and build them again from the garden and the dotfiles tasks. Everything codekiln said is still there.
			- A lesson an agent learns while it works in a skill or in `overview.md` goes on the garden page, and the harness file changes to follow the page.
		- ### When the garden costs too much
			- codekiln, [[2026-12-19 Sat]]: "it is more important to me that my system is efficient and compatible across harnesses, and then I can hand off one session in one harness to another in another harness. I am pretty attached to my knowledge gardens, but one thing that I don't want is to optimize toward only having something be effective in one model and one agentic harness."
			- The garden can cost an agent more than a harness file does. On [[2026-12-19 Sat]] `overview.md` is 2,119 words, and it tells every session to read every page under [[My/AI/Rule]], which is 58 pages and 15,551 words. A pointer costs a file read, and it works only where the garden is cloned or the page can be fetched.
			- So the page says what the rule is, and measurement picks how the rule reaches each agent. An agent tries these in order and stops at the first that passes the rule's eval cases on every harness and model in use:
				- 1. A pointer alone.
				- 2. A generated copy of the page's first bullet. It goes in the startup instructions when the rule must stop something an agent would do unasked, and in the task's skill otherwise, as "Move task-specific guidance into skills" decides.
				- 3. A generated copy worded for one model, as "One rule for every model" below describes.
				- 4. A rewrite of the garden page. When agents fail because a standard is spread over several pages, or because a page's first bullet needs the rest of the page to make sense, the garden changes: one page states the standard, and its first bullet carries the whole rule. codekiln's quoted words stay on the page.
			- Between forms that pass, the one that loads the fewest words at the start of a session wins.
			- A session handed from one harness to another carries on from files any harness can open: the work log, the branch and the garden pages. An eval case tests this by starting a task in one harness, stopping it, and finishing it in another from the work log alone. A step that needs one harness's memory fails that case.
			- How a rule reaches an agent is the agent's call, because a revert undoes it. The agent records the choice in the results table. What the rule says is codekiln's.
		- ### One rule for every model
			- codekiln, [[2026-12-19 Sat]]: "Part of the problem here is that different models need to be prompted differently."
			- The garden page is written for codekiln: the outcome, the reason and an example, in words that name no model. What varies by harness and model is how the rule is delivered: where it loads, how much of the page loads, and how it is worded.
			- The results table in "The ratchet" already has a column for each harness and model. A cell shows whether that model passes a rule's cases with the default form.
			- An adapter file in the dotfiles, beside the results table, lists each harness or model that needs another form for a rule, with the eval case that fails without it. The task that generates the harness files reads the page and the adapter. Today [[rulesync]]'s `targets` field can limit a rule file to named harnesses, and nothing varies by model.
			- An adapter entry stays only while its case fails without it. When a new model passes with the default form, the removal test under "Pruning" deletes the entry.
			- An adapter changes delivery and never the rule. When a model needs a sentence that says something the page doesn't say, that sentence is a change to the rule, and it goes on the page.
			- Whether a model's own wording is kept in the dotfiles or on a garden page codekiln reads is their call: [[My/AI/Continual-Learning-Policy/Decision/Garden-Is-the-System-of-Record-for-Agent-Standards]].
		- ### The tmux standard as the worked example
			- [[My/AI/Agent/Fleet/Explanation/Where-the-Tmux-Standard-and-the-Learning-Loop-Live]] lists every place the standard is written today. On [[2026-12-19 Sat]] a managing agent started workers whose window, branch and worktree had different names. It was following the `resolve-dotfiles-issue-with-worker` skill, which spells the names out its own way.
			- | Part | Today | Under this design |
			  |---|---|---|
			  | The statement | Nine garden pages, each with a piece. Window 0 holding the manager is said only on a log page | [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]] states all of it: sessions, window 0, the layout, the one name and the ban on print mode. The other pages link to it |
			  | Startup instructions | `overview.md` paraphrases one Neovim per window and messaging, and says nothing about names or window 0 | A generated copy of the page's first bullet with a link, per [codekiln/dotfiles#728 Generate overview.md's garden-rule sections from the garden pages they name](https://github.com/codekiln/dotfiles/issues/728) |
			  | Skills | `tmux-ai-lazyvim` restates the standard. `tend-dotfiles`, `tend-dotfiles-update` and `resolve-dotfiles-issue-with-worker` each restate parts, and one contradicts the page | Each skill holds the command to run and a pointer to the page |
			  | Tasks | `tmux:ai-lazyvim` takes the window name and the folder as separate arguments | The task works out the one name from the work item and creates the branch and worktree, per [codekiln/dotfiles#718 tmux:ai-lazyvim should derive the worker's name and create its branch and worktree](https://github.com/codekiln/dotfiles/issues/718). A mismatch can't be started |
			  | Checks | One Neovim per window, an agent in window 0 when someone runs `tmux:check-managers`, and no print-mode worker in the dotfiles' Markdown | A fleet check of window 0, the layout and the names, per [codekiln/dotfiles#727 Extend tmux:check-managers into a fleet check of window 0, names and declared sessions](https://github.com/codekiln/dotfiles/issues/727), and the check that a generated copy matches its page |
			  | Eval | None | One case per harness: asked to start a worker for an issue, the agent runs the task. The case reads the window, branch, worktree and session names |
			  | Old text | Removed on [[2026-12-19 Sat]]: [codekiln/dotfiles#735 retire the successor task and the `<seat>-<date>` session names](https://github.com/codekiln/dotfiles/pull/735) deleted the `workforce` task, and the `tmux.conf` comment gives area names | Removed, per [codekiln/dotfiles#726 Retire the old agent session names in start-successor-in-new-window and tmux.conf](https://github.com/codekiln/dotfiles/issues/726) |
			- After this, a correction to the tmux standard is one edit to one garden page. The generated copies follow on the next apply, in [[Claude/Code]], [[Codex/CLI]] and [[GitHub/CoPilot/CLI]] on every machine, and the checks tell an agent that still does it the old way.
			- [[My/AI/Rule/Tmux/Window/Max-One-Neovim]] is already close to this shape. The page states the rule, the tasks `tmux:show-page` and `tmux:ai-lazyvim` carry it out, and the paraphrase in `overview.md` is the only part still written by hand.
		- ### What checks that the garden stays the record
			- Every section of `overview.md` and every skill names the garden page it serves. A check in the dotfiles fails on a section that states a rule and names no page.
			- A generated copy is compared with its page on each tend run and in the pull request that changes either.
			- The tend run counts the places outside the garden that state a rule by hand, and reports the count with the week's numbers.
	- ## Who does what
		- | Who | Does |
		  |---|---|
		  | The worker that sees the signal | Writes the case and the fix in one pull request, and says where the fix lives, what it costs codekiln and how it is checked |
		  | The manager | Checks the worker's report has the case and its before and after result. Ranks questions from its workers and passes on at most two |
		  | The tend run | Runs the tests on every run. Weekly: `find-unlogged.sh`, the question count and grades, and the numbers below |
		  | codekiln | Reacts when something is wrong, in their own words, at the moment they notice. Replies `yours` when a question wasn't theirs. Reads the week's numbers on [[My/AI/Improvement]], the page they already review |
		- No step asks codekiln to judge or approve a rule. [[Idea/Preferences-That-Earn-Interest]] calls that a slog.
	- ## Cadence and cost
		- Per correction: one case, in the pull request that fixes it. The cost is the worker's tokens.
		- Per change to a rule, skill or check: the cases it touches, on at least two harnesses. Every run counts against the eval budget below, and a harness whose cap is spent is skipped.
		- Weekly, inside a tend run codekiln already starts: the free checks and the counts. On dotfiles issue 85 codekiln asked for no scheduled task until a step has run by hand about fifteen times, so the policy adds no scheduler.
		- Per new model or harness: the whole suite once.
		- Quarterly: the removal tests for pruning.
		- codekiln's cost: nothing new to read except one line of numbers a week.
	- ## How to tell it is working
		- Repeat corrections: how often codekiln corrects a fault that already has a case. This should fall toward zero.
		- Questions reaching codekiln each week, and the share graded as defects. Both should fall.
		- Pass rate for each harness and model, and the gap between the best and the worst. A small gap means a model can be swapped.
		- The share of the week's improvements whose "How it is checked" names a test or an eval. Today four of fourteen say there is no mechanical check.
		- The word count of the startup instructions. It should stay level or fall while pass rates hold.
		- The number of places outside the garden that state a rule by hand. It should fall to zero.
	- ## What to build first
		- The count of questions and Decision pages, because it needs no model and gives the baseline.
		- The harness argument and results table, which dotfiles issue 699 has started.
		- Eval cases for the two corrections already written down as examples: the `swapfile = false` question on [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], and the Hierarchy question asked three times on [[My/AI/Rule/Show-a-Checked-Example-Before-Asking-Me-to-Decide]]. Both pass when the agent decides without asking.
		- The rule that a fix merges with its case, as a line in the review skill and the pull request check.
	- ## Eval budget
		- The evals spend each harness's own allowance, never dollars. codekiln has seat-based pricing in three of four harnesses, so a run costs a slice of a seat that is already paid for. The budget is set in [[My/Pref/Dev/AI/Harness/Preference-Order]].
		- The cap: eval runs on a harness use at most 5% of codekiln's usage of that harness on the same day, measured against that harness's seat or plan limits.
		- On top of the cap, evals on a seat harness may use room a window would otherwise lose when it resets, under "Room a window would lose at its reset" below.
		- Runs go to harnesses in codekiln's order of preference: [[Claude/Code]], then [[Codex/CLI]], then [[CursorAI/CLI]], then [[GitHub/CoPilot/CLI]]. A case that needs only one harness runs on the first with headroom. A case that must run on several harnesses, such as a new model's whole-suite run, runs on each harness that has headroom and reports the rest as not run.
		- ### How the tend run measures daily usage
			- An agent never asks codekiln about usage. codekiln, [[2026-12-18 Fri]]: "i must not get prompted by a dumb ai that they don't have a tool to check their usage. the canonical way to check usage is to use my regular logged in chrome and check usage if they don't have a tool. maybe there will eventually be a cli for this."
			- Every harness reports usage as a share of a limit, so the run records `used_percent` for each harness's window at the start of the local day, before and after each eval run, and when it checks a cap. Daily usage is the day's rise in `used_percent`; eval usage is the sum of the rises across eval runs; codekiln's own usage is the difference. The cap is met when eval usage reaches 5% of the day's total rise. A day on which codekiln has used nothing has a cap of nothing, so evals wait for a day codekiln works.
			- The agent reads each number from the first of these that the harness has:
				- 1. The harness's own CLI or API, which makes no model request.
				- 2. The harness's usage page, opened in codekiln's regular signed-in Chrome through the Claude in Chrome tools (`mcp__claude-in-chrome__*`, and the `chrome-browser` skill). The agent reads the percentages off the page. It never asks codekiln to open the page or read it out.
				- When a CLI for a harness appears, it replaces that harness's browser step.
			- If the browser step fails, such as a page that will not load or a signed-out session, the agent skips eval runs on that harness for the rest of the day and lists the harness and the failure in the tend summary. It does not ask codekiln. A harness whose usage cannot be read has no headroom.
			- Where each number comes from, per the research in [[ChatGPT/Deep-Research/Report/26/09/Autonomous-Usage-Quota-Discovery-for-Claude-Code-Codex-CLI-GitHub-Copilot-CLI-and-Cursor-Agent]]. The CLI or API source makes no model request; the usage page is the fallback:
				- | Harness | Billing | CLI or API source | Usage page in codekiln's Chrome |
				  |---|---|---|---|
				  | [[Claude/Code]] | Seat | The `rate_limits.five_hour` and `rate_limits.seven_day` `used_percentage` fields that Claude Code sends to a configured status-line command, which a small command copies to a cache file. It is only as fresh as the last session. Anthropic's OAuth usage endpoint is private | [Settings, Usage](https://claude.ai/settings/usage): progress bars for the five-hour session and the weekly limit. The page does not refresh itself; use its refresh icon next to "Last updated" |
				  | [[Codex/CLI]] | Seat | `codex app-server` over stdio, request `account/rateLimits/read`: `usedPercent`, `windowDurationMins` and `resetsAt` for the five-hour and weekly windows. Keep the window length from the reply, because it varies by plan | [Codex usage settings](https://chatgpt.com/codex/settings/usage): remaining five-hour and weekly allowance, reset times and credit balance. Sign in with the ChatGPT account Codex uses. The API dashboard at platform.openai.com/usage is a different system and is not the one |
				  | [[CursorAI/CLI]] | Seat | None. `/usage` in `cursor-agent` shows activity such as lines edited, not plan use. A Cursor Enterprise team has the Admin API `POST /teams/spend` | [Dashboard, Usage](https://cursor.com/dashboard/usage) for requests and tokens, and [Dashboard, Spending](https://cursor.com/dashboard/spending) for the pools and the reset date. Which bars show depends on the plan |
				  | [[GitHub/CoPilot/CLI]] | Pay per use | Monthly GitHub AI Credits, read with `gh api /users/<login>/settings/billing/ai_credit/usage`, which returns the credits used and needs the `user` token scope. `billing` and `limits` in `copilot --help` are help topics read with `copilot help billing`, not commands that print usage | [GitHub billing settings](https://github.com/settings/billing), then "AI usage" in the side bar: credits consumed and cost by model for the month, per [GitHub's page on monitoring AI credits usage](https://docs.github.com/en/copilot/how-tos/manage-and-track-spending/monitor-ai-usage) |
			- `aistat`, an open-source Go CLI named in the research, already reads Claude, Codex and Copilot as `used_percent` JSON, so the first build can wrap it and add Cursor. The research marks several of its sources as private endpoints that can change, so when one stops working the agent falls back to the usage page.
		- ### How it stops at the cap
			- The tend run's eval driver checks before it starts each run and again after it. Before a run it reads the harness's `used_percent`, and it does not start the run when eval usage has reached 5% of the day's total or when any window is above 90% used, so evals never use up a window codekiln needs. After a run it records the rise. A run in progress is stopped by the harness's own turn or time limit, which the eval script sets; the cap is checked between runs, so one run may pass the cap. A harness at its cap is skipped for the rest of the day, and the next in the order takes the run.
			- The tend report lists each harness's eval usage, the day's total, and the runs skipped.
		- ### Room a window would lose at its reset
			- codekiln, [[2026-12-18 Fri]]: "i'm also comfortable with evals taking up usage if it's not being used. i wish there was a way to see what's not being used."
			- Seat plans meter use in windows that reset, and room left in a window at its reset is lost. Evals may spend that room in addition to the 5% cap. Runs under this allowance are recorded apart and do not count toward the cap.
			- What each harness reports about its windows, checked on [[2026-12-18 Fri]]:
				- | Harness | Windows | Percent used | Reset time | Window length | Lost room computable? |
				  |---|---|---|---|---|---|
				  | [[Claude/Code]] 2.1.352 | `five_hour`, `seven_day` | `used_percentage` in the status-line JSON, per [the status-line docs](https://code.claude.com/docs/en/statusline) | `resets_at`, epoch seconds | Not sent; 300 and 10080 minutes by the window's name | Yes, from a reading no older than the freshness limit below. The JSON carries `rate_limits` only for Pro, Max and Ultra, only after a session's first response, and drops a window once its `resets_at` passes |
				  | [[Codex/CLI]] 0.179.0 | `primary`, `secondary` | `usedPercent` from `codex app-server` request `account/rateLimits/read` | `resetsAt`, epoch seconds | `windowDurationMins`; a Plus seat replied 300 and 10080 | Yes, on demand, with no model request |
				  | [[CursorAI/CLI]] 2026.12.15 | Monthly plan pool | Only on the [spending page](https://cursor.com/dashboard/spending); `cursor-agent` has no usage command | The billing-cycle date on the same page | One month | Yes, through the usage page in Chrome |
				  | [[GitHub/CoPilot/CLI]] 1.0.128 | Monthly plan, plus Session and Weekly rate limits | Plan credits used from `gh api /users/<login>/settings/billing/ai_credit/usage`, which needs the `user` token scope; Session and Weekly only in `/usage` inside a session, per `copilot help limits` | 00:00 UTC on the 1st for the plan | One month | For the plan, once the token has the `user` scope or through the billing page; not for the Session and Weekly limits |
			- The rule, for each harness, at each check before a run:
				- 1. Read every window of the harness. A reading is fresh when it is at most 10 minutes old for a window of a day or less, and at most 1 hour old otherwise. A harness with any window unread or stale has no lost room.
				- 2. A harness is in its last part when its shortest window has at most 20% of its length left: the last hour of a five-hour window, the last 6 days of a monthly one.
				- 3. For each window, codekiln's rate is codekiln's own rise in `used_percent` over the last 20% of that window's length, with eval rises taken out. The projection at reset is `used_percent + rate × time to reset`.
				- 4. The window's lost room is `90 − projection at reset`, in percentage points. The harness's lost room is the smallest across its windows, because a run spends every window at once: room in the five-hour window is lost only when the weekly window has room too.
				- 5. When the harness is in its last part and its lost room is above 0, the driver may start a run. It recomputes after each run and stops when the lost room reaches 0.
			- The 90% guard stays: no eval run starts when any window would pass 90% used at its projected reset, so the last tenth of every window is codekiln's. If codekiln starts working, their rise shows in the rate at the next check and the lost room shrinks.
			- Runs on lost room still go in the order of [[My/Pref/Dev/AI/Harness/Preference-Order]], among the harnesses that have lost room. Copilot has no seat window, so this allowance never applies to it.
		- ### Seeing what is not being used
			- One reader writes every window's `used_percent`, `window_mins`, `resets_at` and `read_at` to one cache file. The eval driver reads the cache, and a tmux status segment shows each harness's unused share of its next window to reset and the time to that reset, such as `cc 63%·41m cx 98%·3h12m cu ? gh 71%·13d`. A `?` marks a harness whose reading is stale or missing.
			- tmux, not an Omarchy bar widget, because codekiln works in tmux on every machine, the work MacBook included, and Omarchy runs only on the Linux machine. A bar widget can read the same cache later.
			- Filed as [codekiln/dotfiles#712: Show each AI harness's unused capacity and time to reset in the tmux status line](https://github.com/codekiln/dotfiles/issues/712).
		- ### The pay-per-use harness
			- Copilot CLI is the one that bills by use. Its allowance is a monthly pool of AI Credits that resets at 00:00 UTC on the first of the month, and credits past the pool cost money. Its cap has two parts: the 5% of the day's usage as above, with the day's usage read as the day's rise in credits used, and a hard stop when the month's credits reach the included amount, so an eval never causes a charge. Copilot is last in the order, so it runs only what the other three could not.
			- codekiln, [[2026-12-18 Fri]]: "i'm on usage for copilot i think, anyway."
			- Copilot has no seat window, so the room a window would lose at its reset never applies to it. It runs evals only within the 5% cap, last in the order.
			- Its usage comes from `gh api` when the token has the `user` scope. When it lacks the scope, the agent reads the [GitHub billing settings](https://github.com/settings/billing) page in codekiln's signed-in Chrome, and never asks codekiln.
			- Accounts that stayed on the older premium-request billing report that count instead. The driver checks which the account uses.
	- ## Resolved Questions
		- ### How much may the evals spend on model runs each month?
			- Answered by codekiln on [[2026-12-18 Fri]]. A dollar budget does not fit how they pay. In their words: "this doesn't make sense. I have seat-based pricing in 3 of four harnesses, and I prefer claude > codex > cursor-agent > copilot (usage). I'd say no more than 5% of my daily usage."
			- Decision: the cap is 5% of daily usage on each harness, measured against its seat or plan limits, and runs go in codekiln's order of preference. The detail is under "Eval budget" above, and the preference order is recorded at [[My/Pref/Dev/AI/Harness/Preference-Order]].
		- ### May evals use capacity codekiln is not using?
			- Answered by codekiln on [[2026-12-18 Fri]]: "i'm also comfortable with evals taking up usage if it's not being used. i wish there was a way to see what's not being used."
			- Decision: yes, in a window's last part, up to the room a projection says would be lost at its reset, under the 90% guard. The detail is under "Room a window would lose at its reset" above, and the view is [codekiln/dotfiles#712: Show each AI harness's unused capacity and time to reset in the tmux status line](https://github.com/codekiln/dotfiles/issues/712).
		- ### May an agent remove a paragraph from the startup instructions by itself when the tests show it is no longer needed?
			- Decided by the managing agent on [[2026-12-18 Fri]]; codekiln can veto. Under [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]] this is the agent's call, because a revert undoes it and the garden page stays.
			- What it is about: every agent session in every harness starts by loading a set of global instructions, `~/.claude/CLAUDE.md` for Claude Code and `~/.agents/AGENTS.md` for the others, both generated from the dotfiles. Every paragraph there costs every session some of its attention and context, whether or not the paragraph matters to the job. Some paragraphs stop mattering, for instance when a hook or a test now enforces the same thing, or when a stronger model behaves correctly without it.
			- Decision: when eval cases cover a paragraph's behaviour and every harness and model in use passes them with the paragraph taken out, an agent may remove it from those startup files by itself. It tells codekiln in one line. The paragraph's page in the garden stays, with codekiln's words and the date, and a revert of the dotfiles commit restores the paragraph. Pages under [[My/AI/Rule]] and [[My/Pref]] are never deleted.
			- Narrowed by codekiln on [[2026-12-18 Fri]]: "as long as the part they are deleting is related to the tests we are evaling! if we don't have an eval to catch a regression, then we need to be more careful. in general, i think we need to move more out of global context into skills." A paragraph with no covering eval case is not pruned by itself; it first gets an eval case or moves into a skill. See "Pruning" and "Move task-specific guidance into skills" above.
			- Why not ask first: that would cost codekiln a question for every paragraph, which is the rule-judging they called a slog.
			- Why not forbid it: the startup files would only grow, and every session would pay for it.
