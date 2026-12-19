tags:: [[Diataxis/Explanation]]
date:: [[2026-12-19 Sat]]
see-also:: [[My/AI/Agent/Fleet]], [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]], [[My/AI/Improvement]], [[My/AI/Continual-Learning-Policy]], [[My/Principle/Own-the-System-Around-the-Models]], [[tmux/session/Decision/One-Session-per-PARA-Area]]

- # Where the tmux standard and the learning loop live
	- How [ready at hand]([[Person/Martin-Heidegger/Book/27/Being-and-Time/Readiness-at-Hand]]) two things are for every agent [[Person/codekiln]] runs, as of [[2026-12-19 Sat]]: the rules for running agents in [[tmux]], and the way an agent turns a correction into a lasting improvement. The test is the one in [[My/Principle/Own-the-System-Around-the-Models]], from [[Person/Satya-Nadella/Blog/26/12/The-Two-Frontiers-of-Intelligence]]: swap any model, harness or machine and keep improving, with less of codekiln's attention each time.
	- ## How ready at hand are the tmux rules
		- An agent working in this garden reads them, because it reads every `My/AI/Rule` page at the start. An agent in any other repository reads only the global rules file, `chezmoi/dot_aiglobal/dot_rulesync/rules/overview.md` in [[My/Dotfiles]], and that file says only "one Neovim per window" and how to message other sessions. It says nothing about session names, window 0 holding the manager, matching names, or LazyVim beside each agent. An agent learns those only if it happens to load the `tmux-ai-lazyvim` skill.
		- The standard is stated in about twenty places. The `workforce:start-successor-in-new-window` task, which renamed sessions to the scheme retired in December, was deleted in [codekiln/dotfiles#735 retire the successor task and the `<seat>-<date>` session names](https://github.com/codekiln/dotfiles/pull/735), and the `tmux.conf` comment now gives area names. Code checks three things: one Neovim per window, that window 0 runs some agent when someone runs `mise run tmux:check-managers`, and that no Markdown in the dotfiles starts a worker in print mode. Nothing checks that a window, its branch, its worktree and its agent session share a name.
	- ## How ready at hand is the learning loop
		- Starting is easy: "correct yourself going forward" triggers the `log-agent-improvement` skill in every harness. Finishing is not. A lesson on [[2026-12-18 Fri]] took ten to twelve steps and four to six pull requests across this garden and the dotfiles before it was merged, applied and logged.
		- Each garden rule is also paraphrased in `overview.md`, so most lessons are written twice and changed in two pull requests. About fifteen of the day's lessons have no log page, and nothing runs `find-unlogged.sh` until the weekly review. Five of the fourteen logged pages say no mechanical check exists.
	- ## Where the tmux standard is stated
		- | Place | What it holds | Kind |
		  | --- | --- | --- |
		  | [[My/AI/Rule/Dev/Workflow/Git Worktree PR/Tmux]] | Session per area of responsibility, one agent per window, manager in the first window | Prose |
		  | [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]] | The window layout: agent left, LazyVim right, sidekick.nvim between them | Prose |
		  | [[My/AI/Rule/Dev/Workflow/Visible-and-Steerable-Workers]] | No print-mode workers | Prose |
		  | [[My/AI/Rule/Tmux/Window/Max-One-Neovim]] | One Neovim per window | Prose |
		  | [[My/AI/Rule/Tmux/Window/Name-After-the-Work-Item]] and [[My/Pref/Dev/Naming/Development-Asset]] | Window, session, branch and worktree share one `<id>-<slug>` name | Prose, said twice |
		  | [[My/AI/Rule/Managers-Hand-Work-to-Workers]] | Managers start workers | Prose |
		  | [[My/AI/Agent/Fleet]] | The five levels, the contractor launch command | Prose, partly out of date |
		  | [[My/AI/Improvement/26/12/18-One-Managing-Agent-per-Tmux-Session]] | Window 0 holds the manager | Log, the only garden page that says it |
		  | `overview.md` in the dotfiles, generated into Claude Code, Codex and Copilot CLI | One Neovim per window, messaging, Herdr opt-in | Paraphrase |
		  | `tmux-ai-lazyvim` skill | Session per area, window 0 manager, layout, window name equals agent name | Prose |
		  | `tend-dotfiles`, `tend-dotfiles-update`, `resolve-dotfiles-issue-with-worker` skills | Layout, print-mode ban, names | Prose, one contradiction |
		  | `tmux-ai-lazyvim-workers` and five other OpenSpec specs | Window 0 manager, sidekick, messaging, tmux config | Spec |
		  | `mise` tasks `tmux:ai-lazyvim`, `tmux:check-managers`, `tmux:window-nvim`, `tmux:show-page`, `tmux:switch-harness` | Build the window, report a session with no manager | Code |
		  | `test/no-print-mode-workers.sh` in lefthook | Refuses print-mode worker commands | Check |
	- ## Where the places disagree
		- `resolve-dotfiles-issue-with-worker` tells an agent to name the branch `codekiln/<n>-<slug>`, the worktree after the branch with `-` for `/`, and the window `ghi-<n>-<slug>`. Those are three names for one piece of work, the mismatch seen on [[2026-12-19 Sat]] in [logseq-encode-garden#800 contractors push and merge a pull request](https://github.com/codekiln/logseq-encode-garden/pull/800), whose branch was `codekiln/fleet-page-pr-workflow` in window `fleet-page-pr-workflow`.
		- `tmux:ai-lazyvim` takes the window name and the directory as separate arguments and never reads git, so nothing stops them differing. When it creates a missing session, window 0 stays empty: only `--manager` puts an agent there.
		- `tmux:check-managers` checks that window 0 runs an agent, not that LazyVim sits beside it, and no hook or timer runs it.
		- [[My/AI/Agent/Fleet]] named sessions by seat and date until [[2026-12-19 Sat]], and its contractor command started Claude with no LazyVim.
	- ## How a lesson travelled on 2026-12-18
		- [[My/AI/Improvement/26/12/18-Draft-for-Others-in-a-Markdown-File]] is a typical case. After the correction: a dotfiles issue; a garden worktree, the rule page, rumdl, a pull request and a merge; a dotfiles worktree and an OpenSpec change; the `overview.md` paraphrase and the skill; a scripted `claude -p` scenario, which failed and was reworded; a dotfiles pull request and merge; a second one to sync and archive the OpenSpec change; the tend-dotfiles finish; a third garden worktree and pull request for the log page; cleanup of three worktrees. Codex and Copilot CLI received the rule and were never run against it.
		- [[My/AI/Improvement/26/12/18-Decisions-on-a-Decision-Page]] is the best case: six pull requests, ending in a test and an eval.
	- ## Proposal
		- ### One home for the standard
			- [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]] becomes the single statement of the tmux standard: sessions, window 0, the layout, names, and the no-print-mode rule. [[My/AI/Rule/Dev/Workflow/Git Worktree PR/Tmux]], [[My/AI/Rule/Tmux/Window/Name-After-the-Work-Item]] and the tmux paragraphs of [[My/AI/Agent/Fleet]] shrink to a link to it. [[My/AI/Rule/Tmux/Window/Max-One-Neovim]] and [[My/Pref/Dev/Naming/Development-Asset]] stay, because they say how, and the standard links them.
			- Everything outside the garden points at that page or is generated from it. The `tmux-ai-lazyvim` skill keeps only the commands. The task header comments and specs cite the page. `overview.md` stops paraphrasing garden rules: a dotfiles task generates each section from the first bullet of the garden page it names, so a lesson is written once and reaches Claude Code, Codex and Copilot CLI on every machine on the next apply.
		- ### Remove the choice, then check what remains
			- `tmux:ai-lazyvim` derives the window name and the agent's session name from the branch checked out in `--dir`, and refuses a worktree directory whose name differs from its branch. Mismatched names then cannot be started.
			- When it creates a session, it starts the session's manager with LazyVim in window 0 first. A new session is a manager and a LazyVim without anyone asking.
			- `tmux:check-managers` becomes a fleet check: every session has a manager in window 0 with one Neovim attached through sidekick.nvim, and every agent window's name matches its branch, its worktree and its agent session. A manager runs it on each check-in beside `tmux:check-prompts`, and tend-dotfiles runs it on each pass.
			- The skills that spell out names differently are fixed to the one name.
		- ### One step from correction to checked lesson
			- "Correct yourself going forward" in any harness hands the lesson to one worker, per [[My/AI/Rule/Managers-Hand-Work-to-Workers]]. That worker edits the one garden page that states the rule, adds the log page to the same pull request, and merges it. It opens a dotfiles pull request only when the lesson needs code, a check or an eval case, and archives the OpenSpec change in that same pull request.
			- The lesson takes the strongest form it fits, in the order [[My/AI/Continual-Learning-Policy]] gives: remove the choice, then a mechanical check, then an eval case, then prose with an example.
			- `find-unlogged.sh` runs in each tend-dotfiles pass, so a missing log page shows up the same day.
		- ### Session naming
			- Whether sessions follow PARA areas, and where they are declared, is codekiln's call: [[tmux/session/Decision/One-Session-per-PARA-Area]].
