logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: superseded
asked-by:: `ghi-880-nvim-memory-cap-decision` in [[Claude Code]]
date:: [[2026-12-21 Mon]]
see-also:: [[systemd/MemoryMax]], [[systemd/oomd]], [[Omarchy/Incident/26/12/systemd-oomd-Killed-Chrome-and-Five-Agents-Around-a-Throttled-Neovim]]

- # How large may a Neovim's scope grow before the kernel stops it?
- ## Why it's mine
	- The worker `ghi-880-nvim-memory-cap-decision`, for [codekiln/dotfiles#880 · Decide the memory cap for Neovim scopes (MemoryMax=3G is untested)](https://github.com/codekiln/dotfiles/issues/880), asks. It will change the cap once you choose.
	- The call weighs your work in an open editor against the rest of the machine: every agent, Chrome and the terminal. You asked "Why would it make sense to kill NeoVim at 2 gigabytes?", and only you can say how much risk to an editor you accept to protect everything else.
- ## Situation
	- At 06:42 on 2026-12-21, the 17 live [[nvim]] scopes held 25 to 711 MB each. The highest any reached since it started was 1.0 GB, `encode-manager`'s. All 17 started this morning, so that covers hours, not days.
		- Most of a scope is its language servers: `lua-language-server` 405 MB, the lsg server 440 MB, Copilot's node 233 MB. The `nvim` process itself held 34 to 63 MB.
	- Each Neovim that `tmux:ai-lazyvim` starts runs in its own scope capped with [[systemd/MemoryMax]] at 3 GB. At the cap the kernel kills the largest process in that scope and touches nothing outside it. That is usually a language server, so the editor and your text stay; the editor itself dies only when `nvim` is the largest process, as in a leak.
		- [chezmoi/dot_config/mise/tasks/tmux/_scope.sh:48](https://github.com/codekiln/dotfiles/blob/6002c187/chezmoi/dot_config/mise/tasks/tmux/_scope.sh#L48), the Neovim line:
		  ~~~sh
		  *) printf '%s\n' MemoryHigh=infinity "MemoryMax=$((3 * gib))" "MemorySwapMax=$gib" ManagedOOMPreference=none ;;
		  ~~~
	- Since 2026-12-20, five Neovims were killed. [[systemd/oomd]] killed four that were doing nothing wrong, as it picked victims while something else filled memory. The 3 GB cap killed one, and that one was the leaking Neovim.
		- | When | Killed by | Neovim scope | Was it the cause? |
		  | --- | --- | --- | --- |
		  | 12-20 10:46:57 | oomd, swap full | `garden-manager` | no: a worker's test at 17.1 GB |
		  | 12-20 10:46:58 | oomd, swap full | `ctrl-caret-explained` | no: the same test |
		  | 12-21 06:02:28 | oomd, pressure | `tmux-log-26-12-21` | no: the throttled, leaking Neovim |
		  | 12-21 06:13:25 | oomd, pressure | `ghi-1207-rename-and-redirects` | no: the same |
		  | 12-21 06:14:44 | kernel, at 3 GB | `garden-manager`, pid 1872481, 2.9 GB | yes: the leak itself |
		- Over the same two days oomd also killed Chrome twice, about seven agent scopes, and the terminal holding three managers.
	- The leak: a Neovim held at its "Press ENTER" prompt grows. Held for 14 hours under the old 2 GB throttle, it reached 2.0 GB. Once the throttle came off at about 06:13, it grew to 2.9 GB in about a minute. [codekiln/dotfiles#858](https://github.com/codekiln/dotfiles/pull/858) stops a new Neovim from waiting at that prompt, and no other cause of the leak is known.
	- `nvim:watchdog` runs every 5 minutes and messages the main manager once about a Neovim over 1 GB, held at a prompt, or silent. It never kills. It started at 06:15, a minute after the kill, and its six runs since found nothing.
	- The machine has 31 GB of RAM and 8 GB of zram swap, with 16.4 GB available at 06:42.
- ## Complication
	- The 3 GB was a guess in [codekiln/dotfiles#850](https://github.com/codekiln/dotfiles/pull/850), never tested against real work. It is three times the largest healthy scope, a margin with nothing behind it.
	- Without a cap, a leak runs until the whole machine is short, and then oomd picks what dies. Both times oomd picked these two days, the cause outlived the bystanders.
- ## Question
	- Should a Neovim's scope have no cap, a large cap that only a runaway reaches, or stay at 3 GB?
- ## Recommendation
	- Raise the cap to 8 GB, the size of a worker agent's cap. No Neovim measured comes within a sixth of it, so an editor doing normal work is never stopped. A leak still dies inside its own scope, before the machine runs short and oomd starts killing agents and Chrome.
- ## Options
	- ### A large cap at 8 GB
		- An editor doing normal work is never stopped: the largest scope measured was 1.0 GB.
		- Unattended leak at 1 GB/min: the watchdog messages the main manager within 5 minutes, at 1 GB. At about 8 minutes the kernel kills the `nvim` process in that scope alone. Nothing else on the machine is touched. You see one desktop notice, and the unsaved text comes back from Neovim's swap file ([codekiln/dotfiles#848](https://github.com/codekiln/dotfiles/pull/848)).
		- Risk: two Neovims leaking at once would hold 16 GB, about all the free memory, and oomd could still pick bystanders. On 12-21 two Neovims were held at the prompt, one at 2.0 GB and one at 672 MB.
		- Reply `8g`.
	- ### No cap
		- Nothing ever stops an editor for its size. The watchdog and swap files are the only net.
		- Unattended leak at 1 GB/min: the watchdog messages the main manager within 5 minutes, and nobody acts. In about 16 minutes the leak has used the 16 GB free. oomd then kills by pressure or swap use, and in both incidents these two days its first picks were bystanders: Neovims, agents, Chrome and the terminal. The leaking Neovim dies last, or never, if the kills free enough room for it to keep growing.
		- Reply `none`.
	- ### Keep 3 GB
		- A leak dies at about 3 minutes, sooner than with 8 GB, and two leaks at once stay at 6 GB.
		- An editor whose language servers pass 3 GB loses its largest language server. No scope has come near that, but the measurements cover one morning, and a larger repository or a heavier language server could get there.
		- Reply `3g`.
- ## Evidence
	- Live scopes: `memory.current`, `memory.peak` and `memory.stat` of each `app-tmux-*-nvim-*.scope` under `app.slice`, read at 06:42 on 2026-12-21.
	- Kernel kill: `journalctl -k` at 06:14:44, `oom-kill:constraint=CONSTRAINT_MEMCG ... app-tmux-garden-manager-nvim-869c1b31.scope` and `Killed process 1872481 (nvim) ... anon-rss:2898856kB`.
	- oomd kills: `journalctl -u systemd-oomd --since 2026-12-20`, lines starting `Marked`, test scopes left out.
	- Watchdog: `journalctl --user -u nvim-watchdog.service`, every run since 06:15 printed `no Neovim is held at a prompt, silent, or over 1024 MB`.
	- The leak and the throttle: [[Omarchy/Incident/26/12/systemd-oomd-Killed-Chrome-and-Five-Agents-Around-a-Throttled-Neovim]], and [codekiln/dotfiles#863 · Watchdog: report a Neovim held at a prompt, unresponsive, or over 1 GB](https://github.com/codekiln/dotfiles/issues/863).
	- The 12-20 swap kill: [[Omarchy/Incident/26/12/systemd-oomd-Killed-Idle-Managers-Before-the-Growing-Worker]].
- ## My Decision
	- **Choice:** none of the three options.
	- **Reason:** [[2026-12-21 Mon]] 06:49, codekiln, relayed by garden-manager:
		- > I don't want to give my approval to a hard-coded cap number without having a Fable agent make a more informed plan. If I give my approval to a hard cap like 8 GB, it kind of relieves my agent's responsibility to design a system that's robust and crash-free... Vim is a terminal-based application. If it's using up so much memory, there's a problem somewhere.
- ## Outcome
	- Superseded by https://github.com/codekiln/dotfiles/issues/887 (a Fable-written plan that designs growth out instead of capping it)
	- The plan: [[Omarchy/Plan/Memory-Stable-Agent-and-Editor-Setup]]. It keeps the 3 GB limit as a backstop sized from a measured 1.2 GB budget, and treats each time it fires as a bug with its own issue.
