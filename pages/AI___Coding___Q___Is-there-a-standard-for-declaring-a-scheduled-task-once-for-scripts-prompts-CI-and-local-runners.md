logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[AI/Coding/Idea/26/12/Declare-a-Scheduled-Agent-Job-Once-and-Run-It-on-Any-Provider]], [[My/Dotfiles/Scheduled-Jobs]]

- # Is there a standard for declaring a scheduled task once, whether it runs a script or an agent prompt, on CI or on a local runner?
	- Asked [[2026-12-26 Sat]]. A repository or an agent plugin often needs a recurring task as part of its lifecycle, per [[My/Pref/Dev/Repo/Setup/Install-Configure-Verify]]: a script such as a [[mise/Task]], or an instruction to an agent such as [[Claude/Code]] or [[Codex]]. Some of those tasks suit CI. Others need a local machine, running under a subscription the person has authorized. I'd like to declare each task once and adopt an existing standard for it, per [[My/Principle/Simplify/Don't Repeat Yourself DRY]] and [[My/Principle/Declarative over Imperative]], rather than invent one.
	- The motivating case is an automatic private backup of a family messenger's site, the one [[AI/App/Idea/Garden-Messenger]] describes with [[Person/Matadorian]]. A nightly job would copy the site's data to a private store. It could be a script, or an agent that checks the copy and reports what changed.
	- ## [[AI Answer]]
		- **Short answer:** no. Each scheduler keeps when a task runs, what it runs and where it runs in its own store. iCalendar's RRULE is the one exception: a standard for when, with no action and no runner. Nothing found spans both scripts and agent prompts while also installing on both CI and a local machine. The closest pieces are RRULE or five-field cron for the schedule, [[gh-aw]] for an agent prompt in a file, and Temporal's and Kubernetes' field names for what happens on overlap and missed runs.
		- Every source below was fetched on 2026-12-26. "Not documented" means the cited page says nothing on the point.
		- ### Three layers in each system
			- Each system answers three questions: **when** (recurrence), **what** (a script or a prompt), and **where** (the runner, and whose identity and credentials it runs under).
			- **POSIX crontab** ([POSIX.1-2024 crontab](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/crontab.html))
				- When: five integer fields with lists and ranges. The spec has no step syntax such as `*/5`, no `@daily` and no time-zone field; `CRON_TZ` is an extension.
				- What: a command run by `sh`.
				- Where: the user's own crontab, as that user. Missed runs, overlap and retry are not documented, and Apple's [launchd guide](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) notes cron jobs don't run while the machine sleeps.
			- **RFC 5545 RRULE** ([RFC 5545](https://www.rfc-editor.org/rfc/rfc5545.txt), with its JSON and XML encodings [RFC 7265 jCal](https://www.rfc-editor.org/rfc/rfc7265.txt) and [RFC 6321 xCal](https://www.rfc-editor.org/rfc/rfc6321.txt))
				- When: RRULE with DTSTART is the richest standard here, with frequency, interval, count, end date, filters, and exclusions. TZID ties it to a time zone, and section 3.3.10 says an instance that lands on a local time skipped by daylight saving is ignored.
				- What: nothing it can run. RFC 5545 deprecated the old PROCEDURE alarm, leaving only audio, display and email alarms.
				- Where: none. It is a calendar interchange format.
			- **systemd timers** ([systemd.timer](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html), [systemd.time](https://www.freedesktop.org/software/systemd/man/latest/systemd.time.html))
				- When: `OnCalendar=`, which can name an IANA time zone. `Persistent=true` runs once at start for missed runs. `RandomizedDelaySec=` and `FixedRandomDelay=` spread machines apart, the second with a stable delay per machine.
				- What: a service unit's command. A timer that elapses while its service still runs doesn't start it again.
				- Where: the system manager or the user's manager, as the unit's user.
			- **launchd** ([launchd.plist(5)](https://keith.github.io/xcode-man-pages/launchd.plist.5.html), [Apple's scheduling guide](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html))
				- When: `StartCalendarInterval`, in local time. Firings missed while the Mac sleeps are merged into one run at wake; a job missed while the Mac is off waits for its next time.
				- What: an argument list.
				- Where: a LaunchAgent as the logged-in user, installed per machine.
			- **Kubernetes CronJob** ([CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/))
				- When: cron syntax plus `.spec.timeZone`. `startingDeadlineSeconds` bounds how late a missed run may start, and only the most recent missed run starts.
				- What: a container's command. `concurrencyPolicy` is Allow, Forbid or Replace.
				- Where: the cluster, as the pod's service account. One controller owns the schedule, so machines never duplicate a run. The page is the only one here that says jobs "should be idempotent", because the controller creates a job only approximately once.
			- **GitHub Actions `on.schedule`** ([events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax))
				- When: cron, in UTC unless an IANA `timezone` is set. A time in the hour skipped by daylight saving moves to the next valid time. Runs can be delayed under load and some queued runs dropped; there is no catch-up. A public repository's schedules turn off after 60 days without activity.
				- What: any steps, so `mise run backup` and `claude -p` both work, if the job installs and authenticates them itself. `concurrency` limits overlap.
				- Where: GitHub's runners or self-hosted runners, with `GITHUB_TOKEN` and repository secrets.
			- **[[gh-aw]]** ([README](https://github.com/github/gh-aw), [schedule syntax](https://github.github.com/gh-aw/reference/schedule-syntax/), [auth](https://github.github.com/gh-aw/reference/auth/), [cache-memory](https://github.github.com/gh-aw/reference/cache-memory/), [repo-memory](https://github.github.com/gh-aw/reference/repo-memory/))
				- When: fuzzy schedules such as `daily around 14:00`, compiled to cron at a time scattered by a hash of the repository and file, or fixed cron, with a time zone.
				- What: a Markdown prompt with YAML frontmatter, for the Copilot, Claude Code, Codex, Gemini or Pi engine. Writes go through `safe-outputs`. The README sends deterministic scripts to plain Actions instead.
				- Where: GitHub Actions only. State can live in `cache-memory`, which the Actions cache evicts after 7 days unused, or `repo-memory`, a git branch. The Claude engine needs an API key or Anthropic workload identity: the auth page says a `CLAUDE_CODE_OAUTH_TOKEN` secret is ignored and subscription billing is not supported.
			- **Claude Code `/loop` and session cron** ([scheduled tasks](https://code.claude.com/docs/en/scheduled-tasks))
				- When: an interval or five-field cron, in the machine's time zone, with jitter. No catch-up for missed fires. A recurring task expires 30 days after it is created.
				- What: a prompt, or a skill.
				- Where: the open session on the local machine, with that session's login and permissions.
			- **Claude Code cloud scheduled tasks**, formerly [[Claude/Routine]] ([routines](https://code.claude.com/docs/en/routines))
				- When: presets in local time, or custom cron read as UTC unless it starts with `CRON_TZ=`, at most hourly.
				- What: a prompt, run as a cloud session on a fresh clone of the repositories. Overlap and catch-up are not documented.
				- Where: Anthropic's cloud, as the person's claude.ai account and on its usage. Saved in the account, with no file in a repository.
			- **[[Claude/Desktop/Scheduled Task]]** ([Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks))
				- When: presets or custom cron in local time. On launch or wake, one catch-up run for the most recent time missed in the last seven days. A run is skipped while the previous run is still going.
				- What: a prompt in `~/.claude/scheduled-tasks/<task-name>/SKILL.md`. The page says the schedule, folder and on-off state are not in that file, so the file alone can't install the task.
				- Where: the person's machine while the app is open, with their login. Deleting the task leaves its folder on disk.
			- **Codex and ChatGPT scheduled tasks**, formerly automations ([scheduled tasks](https://learn.chatgpt.com/docs/automations?surface=app), [non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)), and [[ChatGPT/Task]]
				- When: presets, or an "RFC 5545 recurrence rule (RRULE)". It is the only agent product here that takes RRULE. Missed runs, overlap and time zone are not documented.
				- What: a prompt that can call skills and plugins.
				- Where: the ChatGPT desktop app on the person's machine while it runs, or ChatGPT on the web with no local folder. The published Codex [config schema](https://raw.githubusercontent.com/openai/codex/main/codex-rs/core/config.schema.json) has no schedule keys, so no repository file declares one.
			- **Temporal Schedules** ([schedules](https://docs.temporal.io/schedule))
				- When: intervals or calendar specs, with an IANA time zone and jitter. A catch-up window, one year by default, and backfill for missed times.
				- What: a workflow execution, whose id includes the scheduled time, so a repeated start of the same slot has the same id.
				- Where: workers polling one server, so no duplicates. Overlap policy: Skip by default, or BufferOne, BufferAll, CancelOther, TerminateOther or AllowAll. Pause-on-failure is optional.
			- **Nomad `periodic`** ([periodic](https://developer.hashicorp.com/nomad/docs/job-specification/periodic))
				- When: cron with `time_zone`. `prohibit_overlap` waits for the previous run, and `max_run_duration` ends one that runs too long.
				- What and where: the job's tasks, on the cluster's clients.
			- **Serverless Workflow 1.1.0** ([DSL reference](https://raw.githubusercontent.com/serverlessworkflow/specification/v1.1.0/dsl-reference.md))
				- When: `schedule` with `every`, `cron`, `after` (counted from the last run's end, so no overlap) or `on` an event. No time-zone field.
				- What: tasks, including `run.shell`, and since 1.1.0 calls to agents over A2A and to MCP tools. Retry is declared with `try` and `retry`.
				- Where: any runtime that implements the spec. It can't start a local Claude Code or Codex session except as a shell command.
			- **Others checked:** [CloudEvents](https://github.com/cloudevents/spec/blob/main/cloudevents/spec.md) is an event envelope with no schedule. The [Agent Skills spec](https://agentskills.io/specification) has no schedule field, nor does [AGENTS.md](https://agents.md/), nor the [Claude Code plugins reference](https://code.claude.com/docs/en/plugins-reference).
		- ### Does any one format span scripts and prompts, or CI and local runners?
			- **Scripts and prompts:** GitHub Actions runs either, as a step. gh aw takes a prompt and leaves scripts to plain Actions. Serverless Workflow has shell tasks and agent calls in one file, for workflow engines. cron, systemd and launchd run a prompt only by calling `claude -p` or `codex exec`.
			- **CI and local:** none. gh aw runs only in Actions; a local machine takes part only as a self-hosted Actions runner. Claude Code's loop, Desktop and cloud tasks keep three separate stores. Codex's scheduled tasks live in the desktop app and ChatGPT.
			- **The schedule alone:** five-field cron is the one syntax every runner here accepts. RRULE is the only standard richer than cron, and Codex already takes it.
		- ### The concerns, system by system
			- **Declare once:** files in a repository for Actions, gh aw, Kubernetes and Nomad; one file per machine for systemd and launchd; account or app state, with no repository file, for Claude's cloud and Desktop tasks and Codex.
			- **Opt-in per machine or account:** systemd, launchd and cron need an explicit enable on each machine; Claude and Codex tasks are per account. Actions turns a schedule on when it merges to the default branch, with no opt-in.
			- **No duplicate runs across machines:** only systems with one central controller prevent them: Kubernetes, Temporal, Nomad, Actions and Claude's cloud. The same task installed on two Macs runs twice under cron, systemd, launchd, Claude Desktop or Codex, and none of their docs addresses it.
			- **Idempotency:** Kubernetes states the requirement; Temporal makes each slot's run id deterministic. Everywhere else it is left to the task.
			- **State or cursor:** gh aw's `repo-memory` and `cache-memory` are the only declared stores. Everything else leaves state to the task.
			- **Missed runs:** one merged catch-up run in systemd with `Persistent=`, launchd after sleep, and Claude Desktop within seven days; the latest missed run in Kubernetes, within its deadline; a catch-up window and backfill in Temporal; none in POSIX cron, Actions or `/loop`; not documented for Claude's cloud tasks or Codex.
			- **Time zone:** an IANA zone in Kubernetes, Actions, gh aw, systemd, Temporal and Nomad; TZID in RRULE; local time only in launchd, `/loop` and Claude Desktop; UTC or `CRON_TZ=` in Claude's cloud tasks; undefined in POSIX.
			- **Lock and overlap:** skip-if-running in systemd, Claude Desktop, Nomad, Kubernetes with Forbid, Temporal with Skip, and Actions `concurrency`. Not documented for cron, launchd calendar jobs or Claude's cloud tasks.
			- **Retry:** declared in Kubernetes Jobs, Serverless Workflow, and systemd's `Restart=` on the service. Temporal can pause the schedule after a failure. The agent products offer a manual Run now.
			- **Auth:** the OS user for cron, systemd and launchd; a service account in Kubernetes; `GITHUB_TOKEN` and secrets in Actions; API keys only in gh aw; the person's subscription for Claude's and Codex's own tasks.
			- **Stale detection:** run timeouts in Nomad, Kubernetes Jobs, Temporal and Actions (`timeout-minutes`). Not documented in the agent products.
			- **Uninstall:** a command in systemd, launchd and cron; deleting the file or object in Kubernetes, Nomad and Actions; a button in Claude's and Codex's apps, and Claude Desktop leaves the task's folder on disk.
		- ### What the terms say about subscriptions on CI
			- **Anthropic.** The [Consumer Terms](https://www.anthropic.com/legal/consumer-terms) forbid sharing account credentials and forbid automated access except through an API key or where Anthropic explicitly permits it. The [authentication page](https://code.claude.com/docs/en/authentication) does permit it for one case: `claude setup-token` makes a one-year token for "CI pipelines and scripts where browser login isn't available", on a Pro, Max, Ultra, Team or Enterprise plan. The [legal and compliance page](https://code.claude.com/docs/en/legal-and-compliance) adds that third parties may not route requests through a subscriber's credentials. No page says whether a subscriber may put that token in a third-party CI service such as GitHub Actions, so that is unknown. gh aw ignores the token in any case.
			- **OpenAI.** The [Terms of Use](https://openai.com/policies/terms-of-use/) forbid sharing account credentials. The [Codex CI/CD auth guide](https://learn.chatgpt.com/docs/auth/ci-cd-auth) documents moving a ChatGPT login's `auth.json` to a trusted runner, as an advanced path: API keys stay recommended, one runner or one serialized job stream per copy, and "Do not use this workflow for public or open-source repositories." Whether Plus and Pro plans are meant to use it, as opposed to enterprise plans, is unclear from the guide.
			- So a subscription-run task belongs on a local machine or in the vendor's own cloud tasks. A CI run of an agent uses an API key, billed per run.
		- ### Gap analysis
			- The schedule has a standard. RRULE with DTSTART and TZID covers it exactly, and five-field cron is the subset every runner accepts. Adopt those, and translate RRULE to cron only for a runner that needs it.
			- The prompt has a near-standard. gh aw's Markdown file with frontmatter is the closest declaration of an agent task, and Claude Desktop already keeps a task's prompt as a `SKILL.md` body.
			- Policy has borrowed vocabulary. Temporal's overlap policy, catch-up window and pause-on-failure, and Kubernetes' `concurrencyPolicy` and starting deadline, are tested names for the same choices.
			- Missing everywhere:
				- one action field that holds either a command or a prompt;
				- a list of runners, each opted into per machine or account, with install, verify and uninstall commands;
				- a lock shared across machines, so two Macs don't both run the slot;
				- a declared place for state between runs;
				- a declared credential source for each runner, with a note on what the terms allow there;
				- an uninstall that removes every installed copy, including the files Claude Desktop leaves behind.
		- ### The smallest declaration that composes these standards
			- Since nothing fits, this is a proposal and not yet a preference. It adds no new recurrence or policy vocabulary: the schedule is RFC 5545, the policy names are Temporal's and Kubernetes', and the prompt body is a `SKILL.md`-style Markdown file. One file per task, in the repository or plugin that owns it:
				- ~~~yaml
				  ---
				  name: messenger-site-backup
				  description: Copy the family messenger's site to the private backup store
				  rrule: "DTSTART;TZID=America/New_York:20270101T020000\nRRULE:FREQ=DAILY"
				  action:
				    run: mise run backup:messenger-site   # or: prompt: body, engine: claude
				  overlap: skip            # Temporal's Skip; Kubernetes' Forbid
				  catchup: { latest-within: 24h }
				  retry: { attempts: 2, backoff: 10m }
				  timeout: 30m
				  state: refs/scheduled/messenger-site-backup/cursor
				  lease: refs/scheduled/messenger-site-backup/{slot}   # one machine per slot
				  runners:
				    launchd: opt-in        # installed by `configure` on each Mac that chooses it
				    systemd: opt-in
				    github-actions: skip   # the site's data is private; no secrets in CI
				  ---
				  ~~~
			- The agent version keeps the same frontmatter with `action: { prompt: body, engine: claude, runner-auth: local-subscription }` and a Markdown body telling the agent to check the newest backup, compare it with the last one and report what changed. It runs only on a local runner or a Claude Desktop task, under the terms above.
			- Each runner gets an adapter with the three lifecycle commands from [[My/Pref/Dev/Repo/Setup/Install-Configure-Verify]]: configure installs the task on the runners this machine opts into, verify runs it once under the identity it will run as, and uninstall removes every copy. A run claims its slot by pushing the `lease` ref; a push that finds the ref already there means another machine has the slot, the same claim [[AI/Coding/Idea/26/12/Declare-a-Scheduled-Agent-Job-Once-and-Run-It-on-Any-Provider]] proposes.
			- [[My/Dotfiles/Scheduled-Jobs]] already declares every machine-level job once and renders it to both launchd and systemd, so it covers the script half for one person's machines. This declaration would extend it to tasks owned by a repository or plugin, and to agent prompts.
		- -- AI(harness="Claude Code", model="[[Anthropic/Model/Claude/5/5/Opus]]")
