tags:: [[Idea]]
date-created:: [[2026-12-15 Tue]]
see-also:: [[gh-aw]], [[Claude/Routine]], [[Claude/Desktop/Scheduled Task]], [[ChatGPT/Task]], [[Codex]], [[Person/codekiln/GitHub/clilint/Idea/26/11/Declare checks per technology once for every repository]], [[My/AI/Agent/Design/Log/26/12/27-Sun-scheduled-jobs-a-reason-to-exist-and-harness-state]], [[AI/Coding/Q/Is-there-a-standard-for-declaring-a-scheduled-task-once-for-scripts-prompts-CI-and-local-runners]], [[rulesync/Ref/Review-and-Merge-Policy-Across-Harnesses]], [[ChatGPT/Sites/Report/26/12/Reconcile-Git-Merges-With-Deployed-Sites-and-Artifacts]], [[AI/Coding/Idea/26/12/A-Thin-Cross-Harness-Layer-Over-the-Terminal-Fleet]], [[Secret/Management/Idea/26/12/Declare-a-Sites-Secrets-Once-and-Carry-Them-to-Any-Host]]

- # Declare a scheduled agent job once and run it on any provider
	- One file describes a recurring agent job: its prompt, its schedule, its tools and the limits on what it may change. A runner for each provider carries that file out, whether the provider is a [[gh-aw]] run, a [[Claude/Routine]], a [[ChatGPT/Task]], a [[Codex]] automation, or a LaunchAgent on whichever of codekiln's machines is awake.
	- This is the garden's design for a scheduler of agent jobs: declarative scheduled tasks that a project writes once and that any eligible machine or provider runs. An agent job is one recurring piece of agent work, such as tending a garden every two hours.
	- [[My/AI/Agent/Design/Log/26/12/27-Sun-scheduled-jobs-a-reason-to-exist-and-harness-state]] records the 2026-12-27 discussion that refined it: the project states requirements and each machine states preferences, a policy for missed runs, and a renewable claim on each occurrence. The sections below fold those points in and mark which are decisions.
	- [sitesync](https://github.com/codekiln/sitesync) is the model. It declares a site once in `sitesync.json` and publishes it to GitHub Pages, a Claude artifact or a ChatGPT Site through one adapter per host.
	- ## Problem
		- A recurring agent job today is written for one provider and lives in that provider's format. Moving it means rewriting it, and the choice of provider decides how it is billed.
		- [[gh-aw]] declares a job as a Markdown file and runs it in GitHub Actions. Its default engine bills per run. One run in December 2026 fixed keyboard access in one file and used 5.15M tokens, most of them cache reads. On a Claude or ChatGPT plan the same run would count against the plan's limits instead of adding a charge.
		- In the same repository, every scheduled run was skipped for five weeks. The schedules were off until a repository admin set a variable, and nobody had. The job definitions were fine; the provider's switch was the problem.
		- A [[Claude/Routine]] runs on the plan, but it is saved to one person's claude.ai account and set up in a web form or with `/schedule`. Nothing in a repository declares it, and teammates can't share it.
		- A [[Claude/Desktop/Scheduled Task]] keeps its prompt in `~/.claude/scheduled-tasks/<name>/SKILL.md`, and keeps its schedule, folder and model in the app's own state. A [[Codex]] automation is a file at `~/.codex/automations/<id>/automation.toml` with an `rrule` and a prompt. Both are registered once per machine.
		- Claude Code plugins can't declare a schedule, so a plugin's skill can't say "run me nightly".
		- The goal is overnight jobs that wake every two hours and have a report ready by 8 a.m., written once and run wherever is cheapest and available.
	- ## Jobs this has to serve
		- **A site-sync job.** A tool that keeps one site's copies on several hosts in step pulls data back into git on a schedule and publishes after a merge. It runs a script more often than a prompt, and publishing twice is harmless, so missed runs can merge into one. [[ChatGPT/Sites/Report/26/12/Reconcile-Git-Merges-With-Deployed-Sites-and-Artifacts]] designs the merge-to-deploy half.
		- **A garden-tending job.** An agent reads a knowledge garden's recent changes, fixes what it can, such as a broken link or a misplaced page, writes a short report and opens at most one pull request. Only the newest state of the garden matters. This is the pilot, below.
		- **A collaborative prototype app's job.** Several people, each working through agents in a different harness, share one small app repository. Pull requests stall waiting on a review, a rebase, a fix, a decision or a release. The job finds each stall and tells whoever owns it; the section Reconciling pull requests across agents, below, describes it.
	- ## Existing standards
		- [[AI/Coding/Q/Is-there-a-standard-for-declaring-a-scheduled-task-once-for-scripts-prompts-CI-and-local-runners]] surveyed them in December 2026, for scripts as well as prompts. No standard declares a task once for several runners.
		- **Decision, 2026-12-27.** Adopt RFC 5545 RRULE, with a time zone, for the schedule; five-field cron is the subset every runner takes, and Codex's scheduled tasks already take RRULE.
		- Borrow Temporal's overlap policy and catch-up window and Kubernetes' `concurrencyPolicy` and starting deadline for the policy fields, so none of them is invented here.
		- Only runners with one central controller prevent a duplicate run across machines. Every local runner runs the task once per machine it is installed on, so the slot claim below stays necessary.
		- gh aw ignores a Claude subscription token and needs an API key. Anthropic documents `claude setup-token` for a subscriber's own CI and scripts, but not whether it may sit in a third-party CI service; OpenAI's Codex guide allows a ChatGPT login only on trusted private runners. A plan-billed run therefore stays on a local machine or the vendor's own scheduled tasks.
	- ## What one declaration would hold
		- ### What the project requires, and what each machine prefers
			- **Hypothesis, 2026-12-27.** A job splits in two. The project's declaration states requirements: what the job does, how often it recurs, its missed-run policy, the outputs it may produce, and the capability level its worker needs. It names no engine, model or machine, so it stays the same when a machine changes harness. The earlier draft below put `engine` and `model` in the declaration; they move to the machine.
			- Proposed: a capability level is a short scale that each machine maps to a harness and model, such as `light` for summaries and triage, `standard` for routine edits, and `frontier` for changes across many files. The job adds the tools its worker needs, such as a shell, `git push`, or network access to one host.
			- Each machine keeps its preferences outside every project: which harness and model meet each capability level there, such as [[Claude/Code]] with one model, [[Codex]] with another, or a [[mise]] task for a script; which projects it takes jobs from; the hours it will run; and how much of a plan's limits jobs may spend.
			- A machine is eligible for an occurrence when it opted into the project, has a harness that meets the level and grants the tools, has the repository or can clone it, and the occurrence falls in its hours.
			- Recommendation for choosing among eligible machines: every eligible machine that is awake tries the claim below, and the claim picks one. A machine ranked lower waits a few minutes before trying, so the preferred machine runs the job when it is awake and another takes over when it isn't. No coordinator is added.
			- Revisit after the pilot: whether a level is enough, or a job sometimes has to name an engine, since the same prompt gives different results on different engines.
		- ### Fields every provider can use
			- `name` and `description`.
			- The prompt, as the Markdown body.
			- `imports` with typed inputs, so one shared file serves several jobs that differ by a subject.
			- `skills`: paths to skills in the repository. Claude Code and Codex both read them.
			- `capability`, the worker level above, and `max-turns`. `engine` and `model` belong to each machine's preferences; gh-aw already names `claude`, `codex`, `copilot`, `gemini` and `pi` as engines, which is the list a machine picks from.
			- `schedule`: an RRULE with a time zone, plus an optional window such as 22:00 to 08:00, and `dry_run` and other on-demand inputs. A runner that takes only cron gets a translation.
			- `missed` and `overlap`: the missed-run and overlap policies below.
			- `tools` and `network.allowed`, which map onto Claude Code's permission rules and sandbox and Codex's sandbox modes.
			- `safe-outputs`: what the job may produce. For example, at most one draft pull request into `develop`, at most five changed files, only certain paths, and named labels.
			- A report target: a file in git, a pull request, an issue comment, or a Slack draft.
			- A budget: wall-clock time, and turns or tokens where the provider reports them.
			- The credentials the job needs, by name only.
		- ### Fields that belong to one provider
			- From gh-aw: `on:` events other than the schedule, `if:` expressions on repository variables, `permissions`, `concurrency`, `steps:` that use Actions, and `${{ secrets.* }}`.
			- From a routine: the repositories to clone, the cloud environment's setup script and network level, and the account's connectors.
			- From a local runner: the work folder and a stop file. Which machines run the job is each machine's preference, not the project's.
		- ### A runner block, like sitesync's copies
			- sitesync's manifest says, for each copy of a site, whether a reader can `write`, `form`, `link` or do `none` with each collection, with a reason. A job declaration could do the same for each runner: `run`, or `skip` with a reason.
			- ~~~yaml
			  ---
			  description: Find one accessibility problem and open a draft PR that fixes it
			  capability: frontier           # each machine picks engine and model
			  max-turns: 60
			  schedule: "FREQ=HOURLY;INTERVAL=2;BYHOUR=22,0,2,4,6;BYDAY=MO,TU,WE,TH,FR"   # overnight, weekdays
			  timezone: America/New_York
			  missed: coalesce
			  skills: [.claude/skills/improve-accessibility]
			  safe-outputs:
			    create-pull-request: { draft: true, base: develop, max-files: 5 }
			  runners:                        # proposed key, not part of gh-aw
			    local: run
			    claude-routine: run
			    gh-aw: { skip: "bills per run; use when no plan runner is set up" }
			  ---
			  Find one place where a clickable element has no keyboard support...
			  ~~~
	- ## How each provider would carry it out
		- ### gh-aw in GitHub Actions
			- `gh aw compile` turns the file into a `.lock.yml` workflow. The agent runs read-only in a firewalled sandbox, and a separate job with write access opens the pull request after a threat-detection pass, so `safe-outputs` are enforced by permissions.
			- Billing is per run: Copilot's AI credits for the `copilot` engine, or an API key for `claude` and `codex`.
			- It can't reach a laptop's files or tools, and a job that writes to Jira or Slack needs a credential stored as a repository secret. That credential should belong to a service account, not a person.
			- A schedule runs only when the repository's settings let it. gh-aw has no command that runs a workflow outside Actions; `gh aw trial` still runs in Actions, against a temporary repository.
		- ### Claude routine
			- A runner would create or update the routine with `/schedule`, or a session would do it on request, as sitesync's Claude adapter does: sitesync stops, lists the tool calls for the agent to make, and continues when the agent has saved the results.
			- Runs use the plan, start in a fresh cloud clone, push to `claude/` branches by default, and act as the account owner.
			- It can't run more often than hourly, and each account has a daily cap on routine starts. It can't see local files or local MCP servers. Its API trigger, a `POST` to `/v1/claude_code/routines/{id}/fire` with a per-routine token, lets any outside scheduler start it.
		- ### Claude Desktop scheduled task and Codex automation
			- Both run on the local machine with its files and tools, and only while the app is open and the machine is awake.
			- Desktop's `create_scheduled_task` and `update_scheduled_task` tools let a session reconcile tasks against a file in the repository. A Codex automation is a TOML file that a runner could write directly; the one on codekiln's Mac has `kind = "heartbeat"`, `rrule = "FREQ=MINUTELY;INTERVAL=5"` and a `target_thread_id`, so it repeats inside one existing thread.
			- Neither is set up by cloning a repository. Each machine needs one reconcile step.
		- ### ChatGPT scheduled task
			- Listed at [chatgpt.com/tasks](https://chatgpt.com/tasks) and included in Plus. It runs a prompt in ChatGPT with ChatGPT's tools, and has no repository checkout or shell.
			- It fits a job whose output is a message or a summary. It can't run a repository job.
		- ### A LaunchAgent or cron job on codekiln's machines
			- [[My/Repo/GitHub/codekiln/dotfiles]] has had `claude-headless-job` since 2026-12-15. It runs `claude -p --permission-mode auto` from a prompt file in a work folder, started by a LaunchAgent. It skips a run while the previous run holds its lock, while a stop file exists, on a date other than its `--only-on` date, and on a machine that lacks the prompt file or the work folder. It ends a run after 50 minutes and keeps 14 days of logs, one file per day.
			- It runs on the plan's limits, with the machine's local files, skills and MCP servers, and with codekiln's own git and GitHub credentials.
			- launchd runs a missed calendar job once when the Mac wakes. `pmset repeat wake` can wake a Mac on a schedule, but a closed laptop on battery stays asleep.
			- `safe-outputs` become checks the runner makes before it pushes: count the changed files, compare paths with the allowed list, and open the pull request as a draft. Nothing stops the agent itself from writing elsewhere on the machine, so the work folder should be a fresh worktree.
			- `codex exec` takes the same place as `claude -p` for the `codex` engine.
	- ## Where the sitesync analogy holds
		- One file describes the thing, and an adapter per host carries it out.
		- Credentials live in the adapter. sitesync's library opens no network connection; a job runner's core would read the declaration, decide what is due and call an adapter.
		- sitesync's `plan` lists the copies whose host doesn't show the current build, and `apply` publishes them. A job runner's `plan` would list the providers whose registered job differs from the declaration, and `apply` would register them: write the Codex TOML, call Desktop's scheduled-task tools, update the routine.
		- Some hosts need an agent session to act, and sitesync already handles that by listing tool calls for the agent. Routines and Desktop scheduled tasks work the same way.
		- sitesync's per-copy `write`, `form`, `link` and `none` map to a per-runner `run` or `skip` with a reason.
	- ## Where it breaks
		- A site is the same build on every host. A job is a run, and the same prompt gives different results on different engines and models. Declaring `engine: claude` and running on Codex changes the job.
		- Publishing twice is harmless. Running a job twice opens two pull requests and spends tokens twice. With several runners able to run the same job, one of them must claim each scheduled slot first. sitesync has nothing like this.
		- A runner acts as someone. A site's copies all show the same content, but a job run locally commits as codekiln, a routine commits as the account owner, and gh-aw commits as a bot. Who a pull request comes from, and which credentials reach Jira, depend on the runner.
		- Time matters to a job and not to a site. A missed slot, a run that outlasts its interval, and a time zone all need rules a site never needs.
		- Results come back differently. sitesync pulls rows into git through one format. A job's output is a pull request, a log or a message, and each provider keeps its run history in its own place.
		- A merge that should reach a hosted site is the same problem with an event instead of a clock: one owner per slot, a claim before acting, and a result that is checked rather than assumed. [[ChatGPT/Sites/Report/26/12/Reconcile-Git-Merges-With-Deployed-Sites-and-Artifacts]] designs that for sitesync, including a claim ref that a second machine cannot win, because pushing the same object to an existing ref is not refused while pushing a different one is.
	- ## Missed runs
		- A machine asleep, a provider down or a run that outlasts its interval leaves occurrences that never started. Each job declares one of three policies. The 2026-12-27 discussion left the choice per job and the default open.
		- **skip**: drop the missed occurrences and wait for the next. Kubernetes' starting deadline works this way: "After missing the deadline, the CronJob skips that instance of the Job (future occurrences are still scheduled)" ([Kubernetes CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/)). It suits a job whose output is useless late, such as an 8 a.m. report.
		- **coalesce**: run once for all the missed occurrences, as systemd's `Persistent=` and launchd after sleep do. It suits a job that acts on current state, such as garden tending or a site sync.
		- **catch-up**: run each missed occurrence in order. Temporal's catchup window "controls how late an automated Action can be taken", one year by default, and its `BufferAll` overlap policy starts buffered runs "sequentially" ([Temporal schedules](https://docs.temporal.io/schedule)). It suits a job with one result per period, such as a digest that must exist for each day.
		- Every policy takes a window: an occurrence older than the window is skipped whatever the policy says.
		- Recommendation: default to coalesce, with a window of one interval, because most agent jobs read the current state of a repository. A job that needs one result per period declares catch-up.
		- Overlap is its own field: what happens when an occurrence comes due while the previous run still holds its lease. Default skip, which is Temporal's default and Kubernetes' `Forbid`.
	- ## One run per occurrence: claim and lease
		- **Hypothesis, 2026-12-27.** Running a job on more than one machine needs four parts: an identity for each occurrence, an atomic claim, a lease the holder renews, and a record of the result. The earlier draft had the claim only.
		- **Occurrence identity.** The job's name plus the occurrence's scheduled time in UTC, computed from the RRULE, so every machine computes the same id without asking the others. A coalesced run takes the id of the newest occurrence it covers and lists the others in its result.
		- **Claim.** One write that only one machine can win. In git, each machine pushes a fresh commit that names it to `refs/agent-jobs/<job>/<occurrence>`. The first push creates the ref. A later push of a different commit is refused, because `git push` "refuses to update a remote ref that is not an ancestor of the local ref used to overwrite it" ([git-push](https://git-scm.com/docs/git-push)). The commit has to be new for each machine: pushing the same object to an existing ref is not refused, as [[ChatGPT/Sites/Report/26/12/Reconcile-Git-Merges-With-Deployed-Sites-and-Artifacts]] found.
		- **Lease.** The claim commit carries an expiry, such as ten minutes ahead. The holder renews it with a new commit on top of its own claim before it expires, a fast-forward that succeeds only while nobody else has moved the ref. Kubernetes elects leaders with the same shape: a Lease records a `renewTime`, and `leaseDurationSeconds` is how long candidates "need to wait to force acquire it" ([Kubernetes Lease v1](https://kubernetes.io/docs/reference/kubernetes-api/cluster-resources/lease-v1/)).
		- **Recovery when the holder dies.** Any eligible machine that finds an expired lease may take the occurrence over with a commit on top of the expired claim that names it and counts the attempt. When two try at once, the same refusal picks one. The new holder starts in a fresh worktree; whatever the dead holder left is an unmerged branch at most.
		- **A holder that wakes after losing its lease.** It pushes its work branch and a lease renewal together with `git push --atomic`, where "either all refs are updated, or on error, no refs are updated" ([git-push](https://git-scm.com/docs/git-push)). If another machine took over, the renewal is not a fast-forward, the whole push fails and the stale holder stops. A write outside git, such as opening a pull request through the API, comes after that push, so a short race remains there.
		- Expiry is judged by each machine's clock, so a lease should be several times longer than any clock difference between the machines.
	- ## The state and result of each run
		- States: `due`, `claimed`, `running` while the lease is renewed, then one of `succeeded`, `failed`, `abandoned` (the lease expired with no result), `skipped` or `coalesced`.
		- The holder writes the result as the last commit on the claim ref: occurrence id, machine, the harness, engine and model that actually ran, start and end time, outcome, links to what it produced (a pull request, a report file, a message), tokens or plan usage where the harness reports them, and where the full log is.
		- The engine and model go in the record because the project named only a level; comparing runs needs to know which one ran.
		- A morning summary reads the night's records, so a failed or abandoned run shows there and not only in one machine's log.
	- ## Where claims and results live, and who runs the job
		- Open since 2026-12-27: GitHub as the coordinator, or self-hosted CI. There are two choices of store and two kinds of runner.
		- **Git refs in the job's own repository.** Every authorized machine already reaches it with credentials it has. The refusal of a non-fast-forward push gives the atomic claim, and the refs' history is the audit trail. No new service. Costs: the refs pile up and need pruning, expiry depends on each machine's clock, and every renewal is a push, so short leases on many jobs add load and may meet the host's rate limits.
		- **A shared store**, such as a database or key-value service with conditional writes. The server's clock decides expiry, renewals are cheap, and many runs can be queried at once. Costs: another service to run or pay for, another credential on every machine, and state that lives outside the repository.
		- **A CI runner**, such as GitHub Actions. One central scheduler prevents duplicate runs without a claim, and it runs when every laptop is closed. Costs: an agent there bills per run through an API key, a repository's schedules can sit switched off, and it can't reach a laptop's tools. A self-hosted runner on a laptop puts that machine's logins within reach of workflow code, which GitHub advises against for public repositories, as [[ChatGPT/Sites/Report/26/12/Reconcile-Git-Merges-With-Deployed-Sites-and-Artifacts]] quotes.
		- **A local runner.** Plan billing, the machine's files, skills and MCP servers, and codekiln's own credentials. Costs: it needs the claim and lease, and it runs only while a machine is awake.
		- Recommendation for the pilot: git refs in the job's repository, run by local runners. Revisit a shared store if renewals meet rate limits or the morning summary needs queries git can't answer cheaply.
	- ## Pilot
		- **Decision.** The pilot is one garden-tending job that runs every two hours around the clock, `FREQ=HOURLY;INTERVAL=2` with a time zone, on the two machines codekiln authorized. Only that job: no other project adopts the declaration until the pilot has run. The site-sync and prototype-app jobs above stay motivating cases.
		- It has to show that two eligible machines never both run one occurrence, that a machine stopped mid-run frees its occurrence within one lease, that coalesce does the right thing after a night asleep, and that the result records are enough for a morning summary.
		- **Decision, 2026-12-27.** No new framework before the design exercise on [[Design/Q/key-questions-to-answer-before-starting-project]] has been run on this idea.
	- ## Smallest first version
		- Run the pilot's one declaration on whichever eligible machine is awake, on the plan. Reading the gh-aw declarations a repository already has comes after.
		- A program, proposed and not yet written, called here `agent-job`:
			- `agent-job plan <repo>` reads `.github/workflows/*.md`, prints each job's schedule and the fields it will ignore, such as `permissions` and `steps:`.
			- `agent-job run --due <repo>` finds the jobs whose schedule falls in the last hour, builds each prompt from its imports and body, and runs it through `claude-headless-job` in a fresh worktree.
			- Before pushing, it checks the diff against `safe-outputs` and opens at most one draft pull request.
			- It claims each occurrence with a fresh commit pushed to `refs/agent-jobs/<job>/<occurrence>` and holds it with a lease, as the section One run per occurrence describes. A push of the same commit to an existing ref would not be refused, so each machine's claim is its own commit.
			- It writes the result record to the claim ref and a one-line result to the day's log, and a morning summary reads the records.
		- One LaunchAgent ticks hourly and calls `agent-job run --due` for each repository listed on that machine.
		- Later: an `apply` that registers the same jobs as Claude routines or Codex automations, and a cloud runner with more included usage for nights when no Mac is on.
	- ## Reconciling pull requests across agents
		- In a collaborative prototype repository, each person works through agents in a different harness, and a pull request often waits on another session: for a review, a rebase, a fix, a decision or a release. A recurring job finds each wait and tells the session responsible.
		- **The pilot is a hosted recurring task**, a provider's own scheduled task, not yet a declaration in a repository. If it proves useful, it becomes the second declaration after the garden-tending job.
		- What the job declares:
			- An interval: every two hours in the pilot.
			- Project scope: one repository's open pull requests and its releases, nothing outside it.
			- An independent readiness check: a program, not the agent's judgment, decides whether a pull request can merge, from CI, required reviews, whether the branch is current and whether review threads are resolved. The agent reads its verdict.
			- Responsibility: each pull request has one responsible session. The job claims each occurrence with a lease as above, so a hosted copy and a local copy never both act on one occurrence.
		- Each open pull request gets one class:
			- **Ready**: the check passes for the current head commit. Merge it where the job holds merge authority, otherwise tell the responsible session it can merge.
			- **Review**: waiting on a peer's review. Nudge the reviewer's session.
			- **Rebase**: behind the base branch or in conflict with it. Nudge the author's session.
			- **Fix**: a check fails or a reviewer asked for changes. Nudge the author's session with the failing item.
			- **Actual decision**: a question only a person can answer, such as a product trade-off. Bring it to that person once, with the options.
			- **Obsolete**: replaced by another pull request or by a change already on the base branch. Propose closing it and name what replaced it.
		- **One nudge per state.** A nudge is keyed by pull request, head commit and blocker. The job sends nothing when the key matches one it already sent; a new commit or a different blocker makes a new key. Without this it would repeat itself every two hours on a pull request nobody touched.
		- **Messages go to the responsible peer harness** through the sessions' message channel, never by typing into another session's terminal. Each message names the class, the blocker and the head commit it applies to.
		- **Release reconciliation.** After merges, the job compares what merged with what is deployed and checks the deployed version, such as a build stamp the site serves, instead of assuming the deploy worked. Each release has one owner, claimed like an occurrence, so two sessions never publish the same release. [[ChatGPT/Sites/Report/26/12/Reconcile-Git-Merges-With-Deployed-Sites-and-Artifacts]] designs this merge-to-deploy step.
		- **Where it stops.** On a destructive or security-sensitive action: a force push to the main branch, deleting a branch or data with no other copy, or a change to secrets, permissions or sign-in. It does not stop for ordinary reversible feature work; merging a ready pull request or nudging a peer goes ahead.
		- [[rulesync/Ref/Review-and-Merge-Policy-Across-Harnesses]] lists how [[Claude/Code]], [[Codex/CLI]], [[CursorAI/CLI]] and [[GitHub/CoPilot/CLI]] let a repository allow a merge, ask first, or refuse it. "Only after the readiness check passes" is a condition a permission pattern can't express; in all four harnesses it needs a hook that runs the check before the merge. So the stop rules belong in a hook the job's harness runs, not only in the prompt.
	- ## Open questions
		- ### Where the runner-only fields go
			- `runners:` in the example above is a proposed key. gh-aw validates frontmatter when it compiles, and whether an extra key makes `gh aw compile` fail is unchecked.
			- If it does, runner settings could go in a separate file beside each workflow, such as `improve-accessibility.agent-job.yml`. That keeps the gh-aw file unchanged, at the cost of two files per job.
			- Recommendation: test one extra key against `gh aw compile` before choosing. A separate file is the fallback.
		- ### Whose credentials a shared job uses
			- On codekiln's Mac, a job acts as codekiln: their GitHub token, their Jira login, their Claude plan. That suits codekiln's own repositories. A job a team relies on should act as a service account, and neither a Claude nor a ChatGPT plan offers one.
			- Recommendation: the first version runs only on repositories codekiln owns. A team job waits until there is a non-person credential for it.
		- ### Whether `claude-headless-job` grows into the runner
			- `claude-headless-job` exists today in codekiln's dotfiles and runs one prompt file. `agent-job` is proposed. Either `agent-job` calls `claude-headless-job` once per due job, or `claude-headless-job` learns to read declarations.
			- Recommendation: `agent-job` calls `claude-headless-job`, so the lock, stop file, time limit and logs stay in one tested place.
		- ### Whether a plugin's skill can carry its schedule
			- A `schedule:` key in a skill's `SKILL.md` frontmatter, proposed, would let a plugin ship a job. `agent-job plan` would list scheduled skills from installed plugins alongside the repository's workflows.
			- Recommendation: add it after the first version runs on gh-aw files, so the format is tested on jobs that already exist.
		- ### How to split a night across runners
			- With a Mac sometimes asleep, a routine could take the slots no Mac claimed, started by its API trigger. That costs a routine start from the daily cap for each slot.
			- Recommendation: wait until the local runner has a week of logs showing how many slots go unclaimed.
	- -- AI(harness="Claude Code", model="[[Anthropic/Model/Claude/5/5/Opus]]"), updated 2026-12-28