see-also:: [[Omarchy/Hypothesis]], [[nvim/Decision/Memory-Cap-for-Neovim-Scopes]], [[systemd/oomd]], [[systemd/MemoryMax]], [[Omarchy/Log/26/12/21-Mon]]

- A plan for running my fleet of coding agents, each with a [[nvim]] beside it in [[tmux]], on my 31 GB [[Omarchy]] desktop without out-of-memory kills. Written by Claude Fable 5.2 on [[2026-12-21 Mon]] for [codekiln/dotfiles#887 · Plan a memory-stable agent and editor setup on Omarchy](https://github.com/codekiln/dotfiles/issues/887), after I declined to approve a memory cap for Neovim on [[nvim/Decision/Memory-Cap-for-Neovim-Scopes]].
- # Summary
	- The three incidents of 2026-12-19 to 21 had one shape. Memory went to something nobody was using: a test's files in `/tmp`, a Neovim stopped at a prompt in a pane nobody watched, language servers beside agents that never type. Then [[systemd/oomd]] ended programs that had done nothing wrong.
		- [[Omarchy/Incident/26/12/systemd-oomd-Killed-tmux-and-the-Restart-Changed-Its-Theme]]
		- [[Omarchy/Incident/26/12/systemd-oomd-Killed-Idle-Managers-Before-the-Growing-Worker]]
		- [[Omarchy/Incident/26/12/systemd-oomd-Killed-Chrome-and-Five-Agents-Around-a-Throttled-Neovim]]
	- The plan has seven parts:
		- Each component has a measured budget, and going over it sends an alert and opens an issue.
		- Memory that nobody is using is released: language servers, helper processes, Neovims without a screen.
		- A Neovim never waits at a prompt in a pane nobody watches.
		- A test's files go to disk.
		- oomd judges the fleet and the desktop separately, so a stall in one can't get the other killed.
		- A fleet that was killed or rebooted comes back with one command.
		- Hard limits stay as a backstop, sized from the budgets. A limit that fires is a bug and opens an issue.
	- Every claim below carries a mark:
		- **measured**: read off the running machine or a capture, with its time.
		- **tested**: an experiment that could have come out the other way.
		- **assumed**: unchecked so far, with the test that would check it.
- # Budgets
	- Measured on 2026-12-21 at 18:45 EST unless a row says otherwise, with 11 agents and 10 Neovim scopes running. A budget is what the component should need; the alert fires above it.
	- | Component | Measured | Budget |
	  | --- | --- | --- |
	  | Claude Code process | 100–154 MB each, across 13 | 400 MB |
	  | Agent scope, counting program memory and its files in `/tmp` | 86–161 MB; 100–400 MB across 18 windows on 12-20 | 1 GB |
	  | `nvim` process | 34–63 MB across 17, at 06:42 | 200 MB |
	  | `copilot-language-server` | 170–175 MB private each, at 19:30; 181–262 MB resident | 300 MB |
	  | `lsg lsp` on logseq-encode-garden | 435–455 MB each; 58–67 MB on logseq-garden | 500 MB each, and 150 MB once [codekiln/logseq-gardener#1419](https://github.com/codekiln/logseq-gardener/issues/1419) is fixed |
	  | `lua-language-server` | 395–469 MB | 600 MB |
	  | Neovim scope I'm typing in | 220–710 MB, highest ever 1.0 GB | 1.2 GB |
	  | Neovim scope I haven't touched | 620–660 MB today | 200 MB |
	  | tmux server scope, program memory | 387 MB | 800 MB |
	  | `mise run msg:wait`, one per agent | about 10 MB of `mise`'s own memory and 0.4 MB for the script, at 19:05 | 20 MB, while listeners started before [codekiln/dotfiles#949](https://github.com/codekiln/dotfiles/pull/949) keep their `mise` parent |
	  | Chrome | 754 MB with 13 processes, a quiet moment | 6 GB, provisional |
	  | `/tmp` | 674 MB | 2 GB |
	  | The whole fleet: every tmux scope's program memory | 4.7 GB | 12 GB |
	  | Memory available on the machine | 18.4 of 31.2 GB | alert below 6 GB |
	- The scope figures are **measured** from each scope's `memory.stat` under `app.slice`. The process figures are **measured** from `/proc/<pid>/smaps_rollup`. A budget counts a process's private memory, `Private_Clean` plus `Private_Dirty`, never its resident size, which counts a binary's shared pages again in every process that maps it. The table lives in the dotfiles as `chezmoi/dot_config/memory-metrics/budgets.tsv`, from [codekiln/dotfiles#950 · alert on a component over its memory budget](https://github.com/codekiln/dotfiles/pull/950), which is the source when the two differ. The 06:42 figures are on [[nvim/Decision/Memory-Cap-for-Neovim-Scopes]].
	- A scope's page cache is left out of its budget. A build fills it and the kernel takes it back without stalling anyone. Files in `/tmp` are counted, because `/tmp` is RAM and nothing takes them back.
	- Chrome's budget is **assumed**. One quiet evening is too little to set it from. It should be set from a week of samples.
	- ## The alert
		- `memory:sample` already reads the kernel's counters every 5 minutes ([codekiln/dotfiles#933](https://github.com/codekiln/dotfiles/pull/933), for [codekiln/dotfiles#874 · sample memory leading indicators every 5 minutes](https://github.com/codekiln/dotfiles/issues/874)). It should compare each sample with this table, kept as one file in the dotfiles.
		- A component over its budget in two samples in a row sends the main manager one message that names the component, its tmux window and its size. It also opens an issue, or adds to the open one for that component. I hear about it only through that issue.
		- The sampler reads counters only. It sends nothing to any Neovim.
		- A 5-minute sampler catches slow growth. The leak of 2026-12-21 grew by 1 GB a minute, which is faster than any sampler; the backstop below is for that.
- # Release memory nobody is using
	- ## Language servers start on first use, and stop when I leave
		- At 07:50 on 2026-12-21, 20 Neovims used 1.1 GB and their language servers 6.3 GB, most of them beside agents. **measured**, in [codekiln/dotfiles#881 · Language servers in agent-launched Neovims cost 6.3 GB](https://github.com/codekiln/dotfiles/issues/881).
		- [codekiln/dotfiles#888 · Agent-launched Neovims start language servers on first use](https://github.com/codekiln/dotfiles/pull/888) starts them at my first key press or focus. **tested** by its author in a private tmux server: 689 MB of servers before, none until a key was pressed. It is open.
		- A Neovim I typed in once keeps its servers for good. Stopping them after 30 minutes without focus, and starting them again at the next focus, would keep the cost in step with what I'm looking at. **assumed**; the test is the same measurement as #888's after 30 idle minutes.
	- ## One `lsg lsp` for each garden
		- Each Neovim in logseq-encode-garden or one of its worktrees starts its own `lsg lsp`, and each holds 435–455 MB for about 54 MB of Markdown. **measured**, in [codekiln/logseq-gardener#1419 · lsg lsp holds about 440 MB per Neovim on logseq-encode-garden](https://github.com/codekiln/logseq-gardener/issues/1419).
		- One server for each garden, shared by every Neovim and worktree of it, turns four copies into one. A smaller index turns 440 MB into something near the size of the text. Both belong to logseq-gardener. **assumed** until that issue's heap profile says what the 440 MB holds.
	- ## Waiting for a message costs under 1 MB
		- Each agent waited for messages with `mise run msg:wait`. `mise` stays alive as the parent of the waiting script and holds about 10 MB of its own memory; the script holds 0.4 MB. With 15 agents that is about 150 MB. **measured** from `/proc/<pid>/smaps_rollup` at 19:05 across 11 listeners, in [codekiln/dotfiles#949 · agents wait for messages with no mise parent](https://github.com/codekiln/dotfiles/pull/949). `ps` at 18:40 had shown 63 MB for each `mise` and 0.94 GB across 15, but that is resident size: about 55 MB of it is the `mise` binary's file pages, which every `mise` process shares. A budget counts a process's private memory, never its resident size.
		- Starting the script directly, as `~/.config/mise/tasks/msg/wait <name>`, releases the 10 MB. **tested** in [codekiln/dotfiles#949](https://github.com/codekiln/dotfiles/pull/949): a listener started that way, with no `mise` above it, received a message and exited with it.
	- ## A Neovim without a screen quits
		- At 06:51 on 2026-12-21, 9 of 22 Neovim servers had lost their screen after a restart and still held 938 MB of language servers. **measured**, in [codekiln/logseq-gardener#1419](https://github.com/codekiln/logseq-gardener/issues/1419) and [[nvim/Q/Why-did-Neovim-stay-alive-after-killing-the-tmux-session]].
		- [codekiln/dotfiles#878 · lsg:restart-nvims: catch a restarted Neovim held at a prompt](https://github.com/codekiln/dotfiles/issues/878) covers it: after a restart, a server with no screen and no unsaved text quits, and the launcher stops one left behind when its pane closes.
- # No Neovim waits at a prompt nobody will answer
	- Every Neovim that grew was stopped at a prompt after something automatic happened to it in a pane nobody watched.
	- ## What is known about the leak
		- The Neovim killed at 06:14:44 on 2026-12-21 held 1.93 GB of heap. I counted its strings again for this plan: 5,244,849 copies of "Press ENTER or type command to continue", and no other string more than 20,000 times. **measured** from the capture taken at 06:03.
		- It grew slowly for 14 hours while the kernel throttled it at 2 GB, then by about 1 GB a minute once the throttle came off. **measured** from the kernel log.
		- What makes a held Neovim repeat its prompt is unknown. Every trigger tried in a repro left it flat: [[Omarchy/Hypothesis/What-Makes-a-Held-Prompt-Grow]].
			- Update, later on 2026-12-21: on Neovim 0.13, a UI that draws messages, such as noice, attached while Neovim is held makes it spin. **tested**: [[Omarchy/Hypothesis/A-Messages-UI-Attached-at-Press-ENTER-Spins-Neovim-0-13]]. The status-line lead below is ruled out.
		- A lead no repro has tried: the capture shows that Neovim running `ps` over and over, each run taking 2 to 3 seconds under the throttle. sidekick's status line asks for a process's parent every 5 seconds, and Neovim 0.13 answers by running `ps` and waiting for it inside the status line's redraw ([codekiln/dotfiles#856](https://github.com/codekiln/dotfiles/issues/856)). A wait inside a redraw, in a Neovim stopped at the prompt with [[nvim/Plugin/noice.nvim]] drawing its messages, may draw the prompt again on each turn of the wait. **assumed**; the test is a capped Neovim held at the prompt with the real config, a status line component that waits on a slow command, and its memory sampled every 10 seconds.
	- ## Ways into the prompt, each closed
		- A long startup message: closed by [codekiln/dotfiles#858 · show a long message for 3 s instead of holding Neovim at Press ENTER](https://github.com/codekiln/dotfiles/pull/858). **tested** in a repro: a 15-line notice cleared in about 3 seconds.
		- A file created after Neovim opened it, which asks "W13: File created after editing started": [codekiln/dotfiles#883 · tmux:ai-lazyvim --file on a new page leaves Neovim at W13](https://github.com/codekiln/dotfiles/issues/883), open.
		- An automatic restart that comes back at a prompt or with no screen: [codekiln/dotfiles#878](https://github.com/codekiln/dotfiles/issues/878), open, and the restart check from [codekiln/dotfiles#933](https://github.com/codekiln/dotfiles/pull/933).
		- A Neovim whose language servers never started has nothing to pick up from a new lsg, so `lsg:restart-nvims` should leave it alone. With servers starting on first use, that is most of the fleet, and most automatic restarts go away. **assumed**; the test counts restarts in one `lsg:update` run before and after.
	- ## A held Neovim that is growing
		- `nvim:watchdog` reports a Neovim that is held, silent or over 1 GB, and never ends one. A Neovim held for 10 minutes and growing is in a state with one known ending. Ending it with `SIGTERM` after a capture, with its unsaved text kept in its swap file, stops the leak at megabytes. That is a call for me, listed under "Calls that are mine".
- # A test's files go to disk
	- `/tmp` is RAM, 16 GB of it. Two of the three incidents began with a test writing there: [[Omarchy/Hypothesis/Tests-in-tmp-Fill-RAM]].
	- Today an agent stays out of `/tmp` because its brief tells it to. The launcher can make it the default: start each agent with `TMPDIR` and `CLAUDE_CODE_TMPDIR` set to a folder on disk for its window, under `~/.cache`, and have `tmux:reap-workers` remove the folder with the window.
		- Claude Code 2.1.352 names `CLAUDE_CODE_TMPDIR` in its program file, and this session's scratch folder is under `/tmp/claude-1000`, 230 MB across sessions. **measured**. That the variable moves the scratch folder is **assumed**; the test is one agent started with it set.
	- A scope's `/tmp` files show as `shmem` in its `memory.stat`, 17 MB across the whole fleet this evening. **measured**. The sampler should alert on a scope over 500 MB of it, which names the agent at fault while its files are small.
	- `/tmp` could also be made smaller than half of RAM, so that a test that fills it gets "no space left" and fails by itself. That needs root, and it is listed under "Calls that are mine".
- # oomd judges the fleet and the desktop separately
	- Omarchy lets oomd end programs in one group, `app.slice`, which holds Chrome, the terminals and every agent and Neovim scope. When the group's programs wait on memory 60% of the time for 10 seconds, oomd ends one of its members; when swap passes 90%, it ends the member using the most swap. **measured** from `oomctl` and Omarchy's own settings files.
	- On 2026-12-21 one stalled Neovim scope pushed the whole group past 60%, and oomd ended Chrome twice and five agents: [[Omarchy/Hypothesis/MemoryHigh-Throttling-Spills-Pressure-Into-app-slice]].
	- ## The fleet in its own slice
		- A stall counts in the pressure of the slice the stalled scope sits in, and in no slice beside it. **tested** for this plan at 18:44: a 150 MB test program throttled at 100 MB ran in a throwaway slice beside `app.slice`, with no way to reach a kill. Its own slice read 55–86% for 40 seconds. `app.slice` read 0.00% throughout, and oomd and the kernel ended nothing.
		- So the tmux server and every agent and Neovim scope should run in a slice of their own, `fleet.slice`, beside `app.slice`, with the same two oomd rules set on it. A stall in the fleet can then end only a fleet member, and Chrome's own trouble can't end an agent.
		- That oomd, given the new slice, picks the scope at fault inside it is **assumed**. Checking it needs a real oomd kill, and every kill raises a desktop notice I read as an incident. The first step is a way to run a kill test that the notice ignores, such as a unit name the notifier skips.
	- ## The tmux server
		- The tmux server's scope is marked for oomd to avoid, and has no swap limit. **measured**. A swap kill ignores that mark, and the server's death ends every agent, as on 2026-12-19. It should get `MemorySwapMax=0`, as a manager's agent has. **assumed**, on the reading of oomd's source recorded in `_scope.sh`.
	- ## Timers after a resume
		- Timers that all fired in the second after a resume are now spread out ([codekiln/dotfiles#864](https://github.com/codekiln/dotfiles/issues/864), merged). Whether they tipped an incident is open: [[Omarchy/Hypothesis/Timers-Bunched-at-Resume-Tip-It-Over]].
- # A fleet that died comes back with one command
	- An editor's unsaved text survives a kill: its swap file puts the text back when the file is next opened. **tested** by `test/nvim-recover-unsaved.sh` in the dotfiles, which kills a Neovim with `SIGKILL`. No incident has tested it yet: [[Omarchy/Hypothesis/Swap-Files-Recover-a-Killed-Neovims-Edits]].
	- An agent's conversation survives too. Each agent's work log holds its session's transcript path, and `workforce:restart-agent-in-this-pane` restarts one agent in place. **measured**: both exist in the dotfiles today.
	- Bringing back a whole fleet is still done by hand, window by window. The launcher should record each window's session, folder, role and Claude session id in one state file, and a `fleet:restore` task should rebuild every missing window from it and resume each session. **assumed**; the test kills a private tmux server holding two test agents and restores them.
- # Backstops
	- A hard limit stays on each scope, for the case this plan missed. At the limit the kernel ends the largest process inside that scope and touches nothing outside it: [[systemd/MemoryMax]]. The #862 repro ended a runaway in its own scope in 47 ms: [[Omarchy/Hypothesis/MemoryMax-Ends-a-Runaway-Inside-Its-Own-Box]].
	- Each limit follows from its budget: two and a half times the budget, and at least 2 GB. A Neovim scope's 1.2 GB budget gives the 3 GB it has today. An agent scope keeps 8 GB, because a build's page cache counts toward the limit before the kernel takes it back.
	- While the leak's cause is unknown, the limit is what stops a leak of 1 GB a minute. With no limit, that leak uses the 16 GB that were free in about 16 minutes, and then oomd chooses.
	- A limit that fires is a bug. `memory:watch` already takes a capture at each kernel or oomd kill ([codekiln/dotfiles#884](https://github.com/codekiln/dotfiles/pull/884)). It should also open an issue with the capture's summary, so each trigger gets a cause and a fix.
	- No scope should be throttled below its limit. A worker's agent scope still has `MemoryHigh=6G`. A worker stalled there is ended whole by oomd, agent included. Without the throttle, the kernel ends only the largest process in the scope at 8 GB, usually the runaway test, and the agent lives to report it. **assumed**; it waits on the kill test above.
- # Work items
	- | Item | Where | Issue |
	  | --- | --- | --- |
	  | Budgets file, alert and issue from `memory:sample` | dotfiles | [#938](https://github.com/codekiln/dotfiles/issues/938), merged in [#950](https://github.com/codekiln/dotfiles/pull/950) |
	  | Open an issue at each kernel or oomd kill | dotfiles | [#939](https://github.com/codekiln/dotfiles/issues/939) |
	  | Language servers on first use | dotfiles | [#881](https://github.com/codekiln/dotfiles/issues/881), PR open |
	  | Stop language servers after 30 minutes without focus | dotfiles | [#940](https://github.com/codekiln/dotfiles/issues/940) |
	  | One `lsg lsp` for each garden, and a smaller index | logseq-gardener | [#1419](https://github.com/codekiln/logseq-gardener/issues/1419) |
	  | Wait for messages without `mise` as parent | dotfiles | [#941](https://github.com/codekiln/dotfiles/issues/941) |
	  | Quit a Neovim with no screen; catch a restart held at a prompt | dotfiles | [#878](https://github.com/codekiln/dotfiles/issues/878) |
	  | No W13 prompt on a new page | dotfiles | [#883](https://github.com/codekiln/dotfiles/issues/883) |
	  | `lsg:restart-nvims` skips a Neovim with no language server running | dotfiles | [#942](https://github.com/codekiln/dotfiles/issues/942) |
	  | Test the status-line wait as the leak's trigger | dotfiles | [#943](https://github.com/codekiln/dotfiles/issues/943) |
	  | Agents' temporary files on disk | dotfiles | [#944](https://github.com/codekiln/dotfiles/issues/944) |
	  | A kill test the desktop notice ignores | dotfiles | [#945](https://github.com/codekiln/dotfiles/issues/945) |
	  | `fleet.slice` with its own oomd rules; `MemorySwapMax=0` on the tmux server; no `MemoryHigh` on any scope | dotfiles | [#946](https://github.com/codekiln/dotfiles/issues/946) |
	  | `fleet:restore` | dotfiles | [#947](https://github.com/codekiln/dotfiles/issues/947) |
- # Calls that are mine
	- Each comes to me on its own decision page when its issue is worked.
	- Whether the watchdog may end a Neovim that has been held for 10 minutes and is growing. It weighs an editor against the rest of the machine.
	- Whether `/tmp` gets a smaller size, which needs root through `omarchy:privileged`.
	- Whether to report the leak to Neovim, which goes out in my name and needs a repro from a clean start first.
- # How this plan is checked
	- Each part predicts numbers the daily rollup already collects, and belongs in [[Omarchy/Hypothesis]] as a hypothesis:
		- With language servers on first use, a fleet of 12 idle windows holds under 3 GB of program memory.
		- No Neovim stays at a prompt for more than 10 minutes.
		- With the fleet in its own slice, no oomd kill names Chrome or a terminal while `app.slice` itself is calm.
		- No backstop fires in a week; one that does has an issue the same day.
