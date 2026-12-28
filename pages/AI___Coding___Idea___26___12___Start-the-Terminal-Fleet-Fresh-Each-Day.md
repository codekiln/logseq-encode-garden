tags:: [[Idea]]
date-created:: [[2026-12-26 Sat]]
see-also:: [[My/AI/Agent/Fleet]], [[My/AI/Agent/Fleet/Bed Down]], [[My/Dotfiles/Scheduled-Jobs]], [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]], [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]], [[My/AI/Rule/Merge-Into-My-Uncommitted-Work-Never-Set-It-Aside]], [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]], [[My/AI/Rule/Build-Dotfiles-Behaviors-for-Every-Platform]], [[My/AI/Rule/Tmux/Keep-Sessions-and-Windows-in-Priority-Order]], [[My/AI/Rule/Tmux/Window/Max-One-Neovim]], [[nvim/Plugin/sidekick.nvim]], [[AI/Coding/Idea/26/12/A-Thin-Cross-Harness-Layer-Over-the-Terminal-Fleet]]

- # Start the terminal fleet fresh each day
	- Each morning, on every machine, the [[My/AI/Agent/Fleet]] starts over: the dotfiles are tended, the [[tmux]] server restarts on purpose, and each machine's declared sessions come back with fresh agents beside their [[LazyVim]] panes, on the newest [[mise]] tools. Nothing I left unsaved, typed or in progress is lost on the way.
	- ## The daily sequence
		- 1. **Tend the dotfiles.** The dotfiles manager runs `tend-dotfiles`, so the machine has the day's configs and tool versions before anything restarts.
		- 2. **Restart tmux on a plan.** Once the tend lands, `tmux:restart` records the fleet, waits until nothing blocks, and prints the stop and restore commands. Stopping the server is my go, given in the pane that runs it, per [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]].
		- 3. **Rebuild the declared inventory.** Each tmux session the machine declares comes back with its manager in window 0, and each window comes back in the [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]] layout: [[Claude/Code]] or [[Codex/CLI]] on the left, LazyVim on the right. Sessions and windows come back in priority order, per [[My/AI/Rule/Tmux/Keep-Sessions-and-Windows-in-Priority-Order]].
		- 4. **Give each manager a fresh context.** A manager starts a new conversation, not a resumed one. It reads a short handoff and a list of links to its earlier conversations in its harness, such as a [[Claude/Code]] transcript it could open with [[Claude/Code/--resume]]. It opens one of those only to look up history the day's work needs, and never replays one whole.
		- 5. **Restore each Neovim.** Every Neovim reopens on its files and its window layout, and [[nvim/Plugin/sidekick.nvim]] in each agent window's LazyVim attaches to that window's new agent session. Every process starts from the mise tools the tend just installed.
		- 6. **Protect work in progress.** The restart waits on, and reports, anything a stop would lose:
			- a Neovim buffer with unsaved changes
			- text I typed into an agent's prompt and haven't sent
			- a worker in the middle of a turn
			- work not yet saved where the next session can reach it, such as uncommitted changes in a worktree or a handoff not yet written
	- ## One declaration per machine
		- [[My/Dotfiles/Scheduled-Jobs]] is the model: one declaration in the dotfiles lists every scheduled job, says which machines run it and why a platform is left out, and a generated garden page lists the result. The fleet inventory would work the same way. One file declares, for each machine (the Omarchy desktop, the personal Macs and the work Mac), its tmux sessions in priority order, the manager and harness of each session's window 0, and the standing windows a session opens with.
		- The dotfiles already declare part of this. `chezmoi/.chezmoidata/agents.toml` names `main_session`, the session whose window 0 holds the machine's main manager, per [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]], and each machine overrides it in `~/.config/dotfiles/machine.toml`.
		- Workers are not in the inventory. A worker's window exists while its job does; the manager restarts the ones still running after reading its handoff.
	- ## What the dotfiles do today
		- [codekiln/dotfiles#1091 fleet:restore brings back long-closed windows, skips agentless Neovims, and has no planned-restart path](https://github.com/codekiln/dotfiles/issues/1091) reported three gaps from a dry run on [[2026-12-25 Fri]]. [codekiln/dotfiles#1092 tmux:restart readies the fleet for a planned restart](https://github.com/codekiln/dotfiles/pull/1092) closed all three and merged the same day.
		- The [fleet-restore spec](https://github.com/codekiln/dotfiles/blob/main/openspec/specs/fleet-restore/spec.md) states the current behavior; the reasoning is in the archived change [2026-12-25-fleet-planned-restart](https://github.com/codekiln/dotfiles/tree/main/openspec/changes/archive/2026-12-25-fleet-planned-restart).
			- `fleet:record` runs every 5 minutes and writes one line per agent window to `~/.local/state/tmux-fleet/windows.tsv`: session, window, role, harness, the session its harness resumes, folder, the file its Neovim shows, model and work log. It also records a window that runs only my Neovim, with every file it has open.
			- `fleet:restore --apply` rebuilds the previous server's windows, managers first, then Neovim-only windows, then workers, in batches. Each agent comes back through `tmux:ai-lazyvim --resume` with its recorded session.
			- `tmux:restart` records, waits until no Neovim has an unsaved buffer and no agent pane is working, waiting on a prompt, or holding typed text or a menu, records again, and prints the commands. It never stops the server.
	- ## What this idea adds
		- **A declared inventory beside the recorded one.** `fleet:restore` brings back whatever was open when the server stopped. The daily start brings back what the machine declares, and shows a recorded window outside the declaration so I can keep it or let it go.
		- **Fresh context in place of `--resume`.** A resumed manager carries yesterday's whole conversation into the new day, the problem [[My/AI/Agent/Fleet/Bed Down]] measures. The daily start opens a new session with a handoff and links instead.
		- **Neovim layout for agent windows.** `fleet:record` records files only for a window with no agent; an agent window's LazyVim comes back on the one file the launcher recorded. The daily start restores each Neovim's open files and splits.
		- **Unsaved work beyond the editor.** `tmux:restart` doesn't yet check for uncommitted worktree changes or a missing handoff. When a restart would touch my uncommitted work in a checkout, the result follows [[My/AI/Rule/Merge-Into-My-Uncommitted-Work-Never-Set-It-Aside]].
		- **A trigger.** Today each step is run by hand. The daily start would chain them: the tend first, then the restart once the tend reports success, then the rebuild after my go.
		- **Every platform.** The record timer runs on macOS and Omarchy, and WSL lacks it ([codekiln/dotfiles#993](https://github.com/codekiln/dotfiles/issues/993)). The daily start would cover the same machines and say why one is left out, per [[My/AI/Rule/Build-Dotfiles-Behaviors-for-Every-Platform]].
	- ## Questions
		- Which agent runs the sequence on each machine: the main manager, or the dotfiles manager that runs the tend?
		- Where does each manager's handoff live, so a manager in any harness can read it and the links to its earlier conversations?
		- What starts the sequence: a scheduled job declared with the others on [[My/Dotfiles/Scheduled-Jobs]], or my first message of the day?
