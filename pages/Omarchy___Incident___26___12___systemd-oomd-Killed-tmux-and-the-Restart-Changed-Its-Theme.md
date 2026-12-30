see-also:: [[Omarchy/Log/26/12/19-Sat]], [[Omarchy/Incident/26/12/Dotfiles-Handle-Omarchy-Configs-Six-Ways]], [[systemd/oomd]], [[tmux/Option/status-position]], [[tmux/Option/status-right]], [[Omarchy/Incident/26/12/systemd-oomd-Killed-Idle-Managers-Before-the-Growing-Worker]]

- [[2026-12-19 Sat]] While I was away, every tmux session closed at 04:15 EST, taking about sixteen Claude Code agents with it. When I started Ghostty and tmux again, the status bar sat at the top and the clock was gone.
- # What ran out of memory
	- [[systemd/oomd]] killed the cgroup that held my whole [[tmux]] server. Memory was at 30.1 of 33.5 GB and all 8 GB of swap was used, past oomd's 90% limit.
		- ~~~
		  $ journalctl -u systemd-oomd --since -36h
		  04:15:22 systemd-oomd: Marked .../app-graphical.slice/app-Hyprland-foot-3d0d50e9.scope for killing due to memory used (30147710976) / total (33487851520) and swap used (8589733888) / total (8589930496) being more than 90.00%
		  $ journalctl --since '2026-12-19 04:14' --until '2026-12-19 04:20'
		  04:15:22 systemd[1318]: app-Hyprland-foot-3d0d50e9.scope: Consumed 13h 33min 6.141s CPU time over 1d 5h 40min 31.758s wall clock time, 22.9G memory peak, 5.6G memory swap peak.
		  ~~~
	- The cgroup oomd killed belonged to a foot terminal, opened on 2026-12-13 at 20:50. The tmux server was started from that terminal and stayed in its cgroup, along with every session, agent and Neovim inside tmux. A terminal on its own doesn't use 13 hours of CPU or 22.9 GB. The new tmux server sits in the cgroup of the Ghostty window that started it, `app-ghostty-surface-transient-3490993.scope`, which shows the same pattern.
		- ~~~
		  $ journalctl --user | grep 3d0d50e9
		  2026-12-13T20:50:08 uwsm_app-daemon: sent: exec systemd-run --user --scope ... --unit=app-Hyprland-foot-3d0d50e9.scope --description=foot ... -- foot --working-directory=/home/codekiln
		  ~~~
	- The kernel's own OOM killer never ran: `journalctl -k` has no OOM kill lines. The `OOM killer disabled/enabled` lines at 04:07 come from the suspend and resume.
	- [[Ghostty]] didn't crash. Its process, started 2026-12-17 at 19:25, is still running. Its windows closed because each one ran a tmux client, and the clients exited when the server died.
	- The `Logseq` core dump at 04:15:55 (`coredumpctl list`, SIGTRAP, PID 1359100) is a side effect. That Logseq app was started by a logseq-gardener agent in tmux and died at the moment of the kill.
- # What filled memory
	- oomd keeps no breakdown by process, so this comes from what was running and what is still in memory.
	- About sixteen [[Claude Code]] sessions wrote to their transcripts in the hour before 04:15, with their subagents, the Neovim beside each one, and a logseq-gardener `/loop` session that started the Logseq desktop app about every 18 seconds from 04:08 to 04:13.
	- `/tmp` lives in RAM (`tmpfs`, capped at 15.6 GB), and agents had filled it. A file in `/tmp` counts as memory and stays after the process that wrote it dies. After the kill, `/tmp` still held 12.4 GB:
		- `/tmp/ai-lazyvim-name.IVoHtx`, 5.6 GB, created at 04:14:23. A worker for [codekiln/dotfiles#718 · derive worker names](https://github.com/codekiln/dotfiles/issues/718) ran `git commit` at 04:14:21. The [[lefthook]] pre-commit hook ran the new test `test/tmux-ai-lazyvim-derive-name.sh`, which points `XDG_DATA_HOME` and `XDG_CACHE_HOME` into a folder under `/tmp`. [[mise]] stores its tools under those folders, so it installed every tool again into RAM: 3.7 GB in `data/mise` and 1.9 GB in `cache/mise`. oomd fired a minute later. The kill stopped the test before its cleanup could run, so the folder is still there.
		- Claude Code scratch folders, 6.7 GB in `/tmp/claude-1000`. The logseq-gardener `/loop` session's scratch folder alone is 4.8 GB, holding several copies of this garden and of the built site.
- # Why the tmux theme changed
	- The old tmux server had loaded its config when it started on 2026-12-13. A tmux server reads its config only when it starts, so the server kept the old look after the files changed. The new server, started at 05:14, read what is on disk now.
	- [codekiln/dotfiles#710 · layer tmux and Git on Omarchy; plain files elsewhere](https://github.com/codekiln/dotfiles/pull/710), for [issue 692](https://github.com/codekiln/dotfiles/issues/692), merged on 2026-12-18 at 20:37 EST, and chezmoi wrote the files at 20:40. Before #710, the dotfiles wrote the whole `~/.config/tmux/tmux.conf`, which left the status bar at tmux's defaults: at the bottom, with the time and date on the right. After #710, `~/.config/tmux/tmux.conf` is [[Omarchy]]'s own file with one line added at the end to source `~/.config/tmux/dotfiles.conf`. Omarchy's file sets `status-position top` and a `status-right` showing the host name, and `dotfiles.conf` overrides neither.
		- ~~~
		  $ tmux display -p '#{config_files}'
		  /etc/tmux.conf,/home/codekiln/.tmux.conf,/home/codekiln/.config/tmux/tmux.conf
		  $ diff ~/.config/tmux/tmux.conf ~/.config/tmux/tmux.conf.omarchy
		  107d106
		  < source-file -q ~/.config/tmux/dotfiles.conf
		  $ grep -n status-position ~/.config/tmux/tmux.conf
		  85:set -g status-position top
		  $ tmux show -g status-right
		  status-right "#[fg=blue]#{?pane_in_mode,COPY ,}#{?client_prefix,PREFIX ,}#{?window_zoomed_flag,ZOOM ,}#[fg=brightblack]#h "
		  ~~~
	- The OpenSpec change in #710 wrote this down as intended. `specs/omarchy-config-layering/spec.md` says "Omarchy's settings the dotfiles don't state, such as `status-position top`, still apply", and `specs/chezmoi-managed-tmux/spec.md` says the config "SHALL leave `status-left`, `status-right`, `status-right-length`, and `status-style` at stock values". Before #710, stock meant tmux's defaults. After #710, it means Omarchy's values, which put the bar on top and drop the clock. I never asked for that change.
	- Ghostty's look didn't change. #710 also changed Ghostty's files at 20:40, but on Omarchy `~/.config/ghostty/dotfiles.conf` still sets only the font size, and the theme still comes from Omarchy's current theme. The Ghostty process never restarted.
- # Timeline (EST, UTC−05:00)
	- **2026-12-13 20:50** foot opens; the tmux server starts inside foot's cgroup.
	- **2026-12-18 20:37** dotfiles #710 merges; at 20:40 chezmoi writes the Omarchy-based `tmux.conf`. The running server keeps its old settings.
	- **2026-12-19 04:07** the computer resumes from suspend.
	- **04:08–04:13** the logseq-gardener `/loop` agent starts the Logseq app about every 18 seconds.
	- **04:14:21** the dotfiles #718 worker commits; the pre-commit test begins installing tools into `/tmp/ai-lazyvim-name.IVoHtx`.
	- **04:15:22** systemd-oomd kills foot's cgroup, and with it the tmux server, every agent and every Neovim in tmux. Logseq dumps core.
	- **05:14:48** I start tmux again from Ghostty. It loads the Omarchy-based config: status bar on top, no clock.
- # Fixes proposed to dot-manager
	- Put the status bar back the way it was: set `status-position bottom` and tmux's stock `status-right` in the dotfiles' tmux settings, which `dotfiles.conf` loads after Omarchy's file, and change the #710 spec lines quoted above to match.
	- Make `test/tmux-ai-lazyvim-derive-name.sh` keep mise's tools where they are, for example by setting `MISE_DATA_DIR` and `MISE_CACHE_DIR` to the real folders, so the test stops installing several GB into RAM on every commit. Remove the leftover `/tmp/ai-lazyvim-name.IVoHtx`.
	- Start each agent window in its own systemd scope, for example with `systemd-run --user --scope` in `tmux:ai-lazyvim`. oomd would then kill the largest agent instead of the whole tmux server.
		- On 2026-12-20 the panes opened before the tmux server moved to its own scope were still in the terminal's scope, and oomd killed them first: [[Omarchy/Incident/26/12/systemd-oomd-Killed-Idle-Managers-Before-the-Growing-Worker]].
	- Clear old Claude Code scratch folders from `/tmp`, or have long-running agents keep large copies on disk.
