tags:: [[Idea]]
date-created:: [[2026-12-15 Tue]]
see-also:: [[gh-aw]], [[Claude/Routine]], [[Claude/Desktop/Scheduled Task]], [[ChatGPT/Task]], [[Codex]], [[Person/codekiln/GitHub/clilint/Idea/26/11/Declare checks per technology once for every repository]], [[AI/Coding/Idea/26/12/A-Thin-Cross-Harness-Layer-Over-the-Terminal-Fleet]], [[AI/Coding/Idea/26/12/Declare-a-Sites-Secrets-Once-and-Carry-Them-to-Any-Host]]

- # Declare a scheduled agent job once and run it on any provider
	- One file describes a recurring agent job: its prompt, its schedule, its tools and the limits on what it may change. A runner for each provider carries that file out, whether the provider is a [[gh-aw]] run, a [[Claude/Routine]], a [[ChatGPT/Task]], a [[Codex]] automation, or a LaunchAgent on whichever of codekiln's machines is awake.
	- [sitesync](https://github.com/codekiln/sitesync) is the model. It declares a site once in `sitesync.json` and publishes it to GitHub Pages, a Claude artifact or a ChatGPT Site through one adapter per host.
	- ## Problem
		- A recurring agent job today is written for one provider and lives in that provider's format. Moving it means rewriting it, and the choice of provider decides how it is billed.
		- [[gh-aw]] declares a job as a Markdown file and runs it in GitHub Actions. Its default engine bills per run. One run in December 2026 fixed keyboard access in one file and used 5.15M tokens, most of them cache reads. On a Claude or ChatGPT plan the same run would count against the plan's limits instead of adding a charge.
		- In the same repository, every scheduled run was skipped for five weeks. The schedules were off until a repository admin set a variable, and nobody had. The job definitions were fine; the provider's switch was the problem.
		- A [[Claude/Routine]] runs on the plan, but it is saved to one person's claude.ai account and set up in a web form or with `/schedule`. Nothing in a repository declares it, and teammates can't share it.
		- A [[Claude/Desktop/Scheduled Task]] keeps its prompt in `~/.claude/scheduled-tasks/<name>/SKILL.md`, and keeps its schedule, folder and model in the app's own state. A [[Codex]] automation is a file at `~/.codex/automations/<id>/automation.toml` with an `rrule` and a prompt. Both are registered once per machine.
		- Claude Code plugins can't declare a schedule, so a plugin's skill can't say "run me nightly".
		- The goal is overnight jobs that wake every two hours and have a report ready by 8 a.m., written once and run wherever is cheapest and available.
	- ## Existing standards
		- [[AI/Coding/Q/Is-there-a-standard-for-declaring-a-scheduled-task-once-for-scripts-prompts-CI-and-local-runners]] surveyed them in December 2026, for scripts as well as prompts. No standard declares a task once for several runners.
		- Adopt RFC 5545 RRULE, with a time zone, for the schedule; five-field cron is the subset every runner takes, and Codex's scheduled tasks already take RRULE.
		- Borrow Temporal's overlap policy and catch-up window and Kubernetes' `concurrencyPolicy` and starting deadline for the policy fields, so none of them is invented here.
		- Only runners with one central controller prevent a duplicate run across machines. Every local runner runs the task once per machine it is installed on, so the slot claim below stays necessary.
		- gh aw ignores a Claude subscription token and needs an API key. Anthropic documents `claude setup-token` for a subscriber's own CI and scripts, but not whether it may sit in a third-party CI service; OpenAI's Codex guide allows a ChatGPT login only on trusted private runners. A plan-billed run therefore stays on a local machine or the vendor's own scheduled tasks.
	- ## What one declaration would hold
		- ### Fields every provider can use
			- `name` and `description`.
			- The prompt, as the Markdown body.
			- `imports` with typed inputs, so one shared file serves several jobs that differ by a subject.
			- `skills`: paths to skills in the repository. Claude Code and Codex both read them.
			- `engine`, `model` and `max-turns`. gh-aw already names `claude`, `codex`, `copilot`, `gemini` and `pi` as engines.
			- `schedule`: a cron expression with a time zone, plus an optional window such as 22:00 to 08:00, and `dry_run` and other on-demand inputs.
			- `tools` and `network.allowed`, which map onto Claude Code's permission rules and sandbox and Codex's sandbox modes.
			- `safe-outputs`: what the job may produce. For example, at most one draft pull request into `develop`, at most five changed files, only certain paths, and named labels.
			- A report target: a file in git, a pull request, an issue comment, or a Slack draft.
			- A budget: wall-clock time, and turns or tokens where the provider reports them.
			- The credentials the job needs, by name only.
		- ### Fields that belong to one provider
			- From gh-aw: `on:` events other than the schedule, `if:` expressions on repository variables, `permissions`, `concurrency`, `steps:` that use Actions, and `${{ secrets.* }}`.
			- From a routine: the repositories to clone, the cloud environment's setup script and network level, and the account's connectors.
			- From a local runner: the work folder, the machines allowed to run the job, and a stop file.
		- ### A runner block, like sitesync's copies
			- sitesync's manifest says, for each copy of a site, whether a reader can `write`, `form`, `link` or do `none` with each collection, with a reason. A job declaration could do the same for each runner: `run`, or `skip` with a reason.
			- ~~~yaml
			  ---
			  description: Find one accessibility problem and open a draft PR that fixes it
			  engine: claude
			  max-turns: 60
			  schedule: "0 22-6/2 * * 1-5"   # every two hours overnight, weekdays
			  timezone: America/New_York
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
	- ## Smallest first version
		- Run the gh-aw declarations a repository already has, on whichever of codekiln's Macs is awake, with Claude Code, on the plan.
		- A program, proposed and not yet written, called here `agent-job`:
			- `agent-job plan <repo>` reads `.github/workflows/*.md`, prints each job's schedule and the fields it will ignore, such as `permissions` and `steps:`.
			- `agent-job run --due <repo>` finds the jobs whose schedule falls in the last hour, builds each prompt from its imports and body, and runs it through `claude-headless-job` in a fresh worktree.
			- Before pushing, it checks the diff against `safe-outputs` and opens at most one draft pull request.
			- It claims each slot by pushing a ref such as `refs/agent-jobs/<job>/<YYYY-MM-DDTHH>` to the repository. A push to a ref that already exists fails, so only one Mac runs the slot.
			- It writes a one-line result per run to the day's log, and a morning summary the 8 a.m. report can read.
		- One LaunchAgent ticks hourly and calls `agent-job run --due` for each repository listed on that machine.
		- Later: an `apply` that registers the same jobs as Claude routines or Codex automations, and a cloud runner with more included usage for nights when no Mac is on.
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
