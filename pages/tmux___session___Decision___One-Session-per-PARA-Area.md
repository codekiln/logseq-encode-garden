logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-22 09:10 EST
asked-by:: `tmux-standard-one-home`, a worker under `encode-manager-26-12-19-sun`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="One-Session-per-PARA-Area")`
date:: [[2026-12-19 Sat]]

- # Should each tmux session be one PARA area, declared in one file that a task makes real?
	- ## Situation
		- Sessions today are `dotfiles`, `gardens` and `logseq-gardener`, each with a manager in window 0 and a window per job. Earlier work sessions were named for projects, such as `gs-genai-services` and `ca-course-agent`.
		- [[My/AI/Rule/Dev/Workflow/Git Worktree PR/Tmux]] says a session names "an area of responsibility - either a full repository or an area of responsibility within a particular repository". [[My/Pref/Dev/Naming/Development-Asset]] names windows, branches and worktrees, and leaves sessions open.
		- On [[2026-12-19 Sat]] you said: "Hierarchies are important to me here. Distinct tmux sessions represent distinct areas of work. They're like buckets of activity. Ideally I'd have some kind of convention about where to declare tmux sessions. One convention could be using Tiago Forte's PARA method."
		- On [[2026-12-18 Fri]] you said, recorded in [codekiln/dotfiles#604 Declare the day's tmux sessions in a file](https://github.com/codekiln/dotfiles/issues/604): "Eventually, I think I want some way to manage my sessions using a file that explains some of this kind of stuff and declares the sessions I want based on the projects that are at hand." That fits [[My/Principle/Declarative over Imperative]] and your earlier question [[tmux/Q/How can I make a declarative config of sessions windows panes]].
	- ## Complication
		- No rule says what a session is named for, and no file lists the sessions. Each manager picks, so the picker shows whatever names the day's agents chose.
		- [[Person/Tiago Forte/Blog/23/02/The PARA Method]] has four buckets, and only two describe live work: a **project** has a goal and an end, an **area** needs ongoing attention. Resources and archives are reference and history, which live in the gardens and in merged pull requests.
		- Work areas are private, and this garden and the dotfiles are public.
		- `tmux-standard-one-home` asks while working out one home for the tmux agent standard, in [[My/AI/Agent/Fleet/Explanation/Where-the-Tmux-Standard-and-the-Learning-Loop-Live]].
		- How the day's work is bucketed is how you see and steer all of it. It weighs your own way of organizing your life, [[Person/Tiago Forte/PARA]], against simplicity, and only you can weigh that.
	- ## Question
		- What is a tmux session named for, and where are the sessions declared?
	- ## Recommendation
		- A session is one PARA area, named for it in lowercase with hyphens: `dotfiles`, `gardens`, `logseq-gardener`, and one per work area. A project is a window in its area's session, named `<id>-<slug>` like its branch, and it closes when the project ends, so a closed window is the archive. Sessions are declared in one file in the dotfiles, with work areas in a local file beside it that is never committed, and `mise run tmux:apply` starts any missing session with its manager and LazyVim in window 0, and lists sessions the file doesn't name without closing them.
		- Areas change slowly, so the picker shows the same buckets every day. Projects come and go as windows, which [[My/AI/Agent/Fleet]] already treats as jobs that finish.
	- ## Options
		- ### Areas as sessions, projects as windows, declared in one file
			- Stable session names you can learn, and a manager per area that outlives each project. A file you edit to add an area, and a task that makes tmux match it.
			- A large project shares its area's session with small ones. Needs a dotfiles change to build `tmux:apply`, which [codekiln/dotfiles#604](https://github.com/codekiln/dotfiles/issues/604) already proposes.
			- Reply: `areas`
		- ### Both areas and projects as sessions, with a PARA prefix
			- `a-dotfiles`, `p-launch-site`: a big project gets its own session and manager, and the prefix sorts areas apart from projects in the picker.
			- More sessions and managers, more memory, and a project session to close by hand when it ends. The prefix is a new convention to learn.
			- Reply: `prefix`
		- ### Areas as sessions, no declaration file
			- The naming rule alone, written into the tmux standard. Nothing to build.
			- Each manager still starts sessions by hand, and nothing notices a missing or stray session.
			- Reply: `name-only`
	- ## Evidence
		- Live sessions at 05:55 ET: `dotfiles` (window 0 `dot-manager`), `gardens` (window 0 `encode-manager`, window 1 `tmux-standard-one-home`), `logseq-gardener` (window 0 `gardener-manager`, two job windows).
		- [[My/AI/Agent/Fleet]] used `<agent>-<REPO>-YYYY-MM-DD-<day>-HHMM` until [[2026-12-19 Sat]]. The dotfiles retired `workforce:start-successor-in-new-window`, the task that renamed sessions to that form, in [codekiln/dotfiles#735](https://github.com/codekiln/dotfiles/pull/735). A managing agent now starts its successor with `tmux:ai-lazyvim --manager --prompt-file <handoff>`, and the session keeps its area name.
		- [[My/AI/Improvement/26/12/18-One-Managing-Agent-per-Tmux-Session]] records the manager in window 0 of each session.
	- ## My Decision
		-
