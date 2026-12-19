author:: [[Anthropic/Model/Claude/5/2/Fable]]
date:: [[2026-12-18 Fri]]
see-also:: [[My/Principle/Own-the-System-Around-the-Models]], [[Idea/Preferences-That-Earn-Interest]], [[Person/Satya-Nadella/Blog/26/12/The-Two-Frontiers-of-Intelligence]], [[Omarchy/Incident/26/12/Dotfiles-Handle-Omarchy-Configs-Six-Ways]], [[My/AI/Rule/Suggest-Fixes-That-Reach-Every-Agent]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], [[My/AI/Rule/Prune useless commandments]], [[My/AI/Improvement]], [[My/Pref/Dev/AI/Harness/Preference-Order]]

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
		  | The `codekiln-review` skill's learning step | Review comments codekiln wrote by hand | Last run on 2026-09-24, four runs in all, per [dotfiles issue 85, run the codekiln-review learning step on a schedule](https://github.com/codekiln/dotfiles/issues/85) |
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
		- The always-on global rules, `overview.md` in the dotfiles, are 2,119 words that every session in every harness reads. Each paragraph there has to earn its place.
		- The test is an ablation: run a rule's eval cases with the rule removed. `merge-into-open-nvim-buffer` already runs each agent with the design and without it. When every harness and model in use passes without the rule, the rule has stopped earning its keep. The Hatchery essay predicts this: written guidance helped weaker models and did nothing measurable for the strongest.
		- What an agent then does, most likely first:
			- Move the paragraph out of the always-on rules. Its garden page stays, with codekiln's words and the date.
			- Delete prose that a mechanical check now enforces.
			- Delete a check that tests what another check already tests.
		- A rule with no case and no example is a candidate too: write its case, or name it in the weekly numbers as unproven.
		- A rule that agents cite where it has no bearing is pruned from that place, which is how [[My/AI/Rule/Prune useless commandments]] began.
		- Pages under [[My/AI/Rule]] and [[My/Pref]] are codekiln's own statements. Agents add codekiln's quoted words to them and never delete them.
	- ## Who does what
		- | Who | Does |
		  |---|---|
		  | The worker that sees the signal | Writes the case and the fix in one pull request, and says where the fix lives, what it costs codekiln and how it is checked |
		  | The manager | Checks the worker's report has the case and its before and after result. Ranks questions from its workers and passes on at most two |
		  | The reviewer, `codekiln-review` | Refuses a fix that has no case and no stated reason. Runs its own learning step during the weekly tend run |
		  | The tend run | Runs the tests on every run. Weekly: `find-unlogged.sh`, the question count and grades, and the numbers below |
		  | codekiln | Reacts when something is wrong, in their own words, at the moment they notice. Replies `yours` when a question wasn't theirs. Reads the week's numbers on [[My/AI/Improvement]], the page they already review |
		- No step asks codekiln to judge or approve a rule. [[Idea/Preferences-That-Earn-Interest]] calls that a slog.
	- ## Cadence and cost
		- Per correction: one case, in the pull request that fixes it. The cost is the worker's tokens.
		- Per change to a rule, skill or check: the cases it touches, on at least two harnesses. Every run counts against the eval budget below, and a harness whose cap is spent is skipped.
		- Weekly, inside a tend run codekiln already starts: the free checks and the counts. On dotfiles issue 85 codekiln asked for no scheduled task until a step has run by hand about fifteen times, so the policy adds no scheduler.
		- Per new model or harness: the whole suite once.
		- Quarterly: the ablation runs for pruning.
		- codekiln's cost: nothing new to read except one line of numbers a week.
	- ## How to tell it is working
		- Repeat corrections: how often codekiln corrects a fault that already has a case. This should fall toward zero.
		- Questions reaching codekiln each week, and the share graded as defects. Both should fall.
		- Pass rate for each harness and model, and the gap between the best and the worst. A small gap means a model can be swapped.
		- The share of the week's improvements whose "How it is checked" names a test or an eval. Today four of fourteen say there is no mechanical check.
		- The word count of the always-on rules. It should stay level or fall while pass rates hold.
	- ## What to build first
		- The count of questions and Decision pages, because it needs no model and gives the baseline.
		- The harness argument and results table, which dotfiles issue 699 has started.
		- Eval cases for the two corrections already written down as examples: the `swapfile = false` question on [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]], and the Hierarchy question asked three times on [[My/AI/Rule/Show-a-Checked-Example-Before-Asking-Me-to-Decide]]. Both pass when the agent decides without asking.
		- The rule that a fix merges with its case, as a line in the review skill and the pull request check.
	- ## Eval budget
		- The evals spend each harness's own allowance, never dollars. codekiln has seat-based pricing in three of four harnesses, so a run costs a slice of a seat that is already paid for. The budget is set in [[My/Pref/Dev/AI/Harness/Preference-Order]].
		- The cap: eval runs on a harness use at most 5% of codekiln's usage of that harness on the same day, measured against that harness's seat or plan limits.
		- Runs go to harnesses in codekiln's order of preference: [[Claude/Code]], then [[Codex/CLI]], then [[CursorAI/CLI]], then [[GitHub/CoPilot/CLI]]. A case that needs only one harness runs on the first with headroom. A case that must run on several harnesses, such as a new model's whole-suite run, runs on each harness that has headroom and reports the rest as not run.
		- ### How the tend run measures daily usage
			- Every harness reports usage as a share of a limit, so the run records `used_percent` for each harness's window at the start of the local day, before and after each eval run, and when it checks a cap. Daily usage is the day's rise in `used_percent`; eval usage is the sum of the rises across eval runs; codekiln's own usage is the difference. The cap is met when eval usage reaches 5% of the day's total rise. A day on which codekiln has used nothing has a cap of nothing, so evals wait for a day codekiln works.
			- Where each number comes from, per the research in [[ChatGPT/Deep Research/Report/26/09/Autonomous Usage-Quota Discovery for Claude Code, Codex CLI, GitHub Copilot CLI, and Cursor Agent]]. None of these calls makes a model request:
				- | Harness | Billing | Source of used percent |
				  |---|---|---|
				  | [[Claude/Code]] | Seat | The `rate_limits.five_hour` and `rate_limits.seven_day` `used_percentage` fields that Claude Code sends to a configured status-line command, which a small command copies to a cache file. It is only as fresh as the last session. For a one-shot read the research names Anthropic's OAuth usage endpoint, which is private |
				  | [[Codex/CLI]] | Seat | `codex app-server` over stdio, request `account/rateLimits/read`: `usedPercent`, `windowDurationMins` and `resetsAt` for the five-hour and weekly windows. Keep the window length from the reply, because it varies by plan |
				  | [[CursorAI/CLI]] | Seat | No command in `cursor-agent` reports plan usage. Its `/usage` shows activity such as lines edited, not plan use. An individual seat is read from the Settings usage page in a signed-in browser profile, and a Cursor Enterprise team has the Admin API `POST /teams/spend`. Cursor is third in the order, so this gap costs little: when the usage cannot be read, Cursor gets no eval runs |
				  | [[GitHub/CoPilot/CLI]] | Pay per use | Monthly GitHub AI Credits, read with `gh api /users/<login>/settings/billing/ai_credit/usage`, which returns the credits used. `copilot --help` also lists `billing` and `limits` subcommands, which the first build should try before the API |
			- `aistat`, an open-source Go CLI named in the research, already reads Claude, Codex and Copilot as `used_percent` JSON, so the first build can wrap it and add Cursor. The research marks several of its sources as private endpoints that can change, so the tend run treats an unreadable harness as having no headroom and logs it.
		- ### How it stops at the cap
			- The tend run's eval driver checks before it starts each run and again after it. Before a run it reads the harness's `used_percent`, and it does not start the run when eval usage has reached 5% of the day's total or when any window is above 90% used, so evals never use up a window codekiln needs. After a run it records the rise. A run in progress is stopped by the harness's own turn or time limit, which the eval script sets; the cap is checked between runs, so one run may pass the cap. A harness at its cap is skipped for the rest of the day, and the next in the order takes the run.
			- The tend report lists each harness's eval usage, the day's total, and the runs skipped.
		- ### The pay-per-use harness
			- Copilot CLI is the one that bills by use. Its allowance is a monthly pool of AI Credits that resets at 00:00 UTC on the first of the month, and credits past the pool cost money. Its cap has two parts: the 5% of the day's usage as above, with the day's usage read as the day's rise in credits used, and a hard stop when the month's credits reach the included amount, so an eval never causes a charge. Copilot is last in the order, so it runs only what the other three could not.
			- Accounts that stayed on the older premium-request billing report that count instead. The driver checks which the account uses.
	- ## Resolved Questions
		- ### How much may the evals spend on model runs each month?
			- Answered by codekiln on [[2026-12-18 Fri]]. A dollar budget does not fit how they pay. In their words: "this doesn't make sense. I have seat-based pricing in 3 of four harnesses, and I prefer claude > codex > cursor-agent > copilot (usage). I'd say no more than 5% of my daily usage."
			- Decision: the cap is 5% of daily usage on each harness, measured against its seat or plan limits, and runs go in codekiln's order of preference. The detail is under "Eval budget" above, and the preference order is recorded at [[My/Pref/Dev/AI/Harness/Preference-Order]].
	- ## Open Questions
		- ### May an agent move a paragraph out of the always-on global rules by itself when the evals pass without it?
			- Recommendation: yes, with one line to codekiln and the garden page left in place. A revert restores the paragraph, and waiting for approval would bring back the rule-judging codekiln called a slog.
			- Ask first: codekiln sees every removal, at the price of one question per pruned paragraph.
			- Never remove: no questions, and the always-on rules only grow.
			- This is codekiln's because the global rules are their standing instructions to every agent.
