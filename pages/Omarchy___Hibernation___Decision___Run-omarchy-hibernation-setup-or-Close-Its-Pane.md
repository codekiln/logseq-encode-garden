logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: closed
datetime-last-updated-by-ai:: 2026-12-28 18:31 EST
asked-by:: `ghi-844-oomd-protect-managers`, for `dot-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Run-omarchy-hibernation-setup-or-Close-Its-Pane")`
date:: [[2026-12-28 Mon]]
see-also:: [[Omarchy/Hibernation]], [[systemd/oomd]], [[zram]], [[My/AI/Improvement/26/12/20-Cap-Each-Worker-and-Keep-Managers-Out-of-Swap-Kills]]

- # Run omarchy-hibernation-setup on the computer, or close the pane that holds it?
- ## Closed
	- On 2026-12-28 encode-manager withdrew the question, so the outcome is close: dot-manager closes the window, and `omarchy-hibernation-setup` stays unrun. codekiln didn't make this call; `## My Decision` stays empty.
	- encode-manager's reason: this page's own evidence shows the OOM problem is fixed without hibernation. oomd has logged no kill in 7 days, and the scope limits from [dotfiles#850 · tmux scopes: memory limits by role](https://github.com/codekiln/dotfiles/pull/850) do the work, so codekiln's sudo, a 31 GiB swapfile and a boot-image rebuild aren't justified.
	- Revisit when a real [[systemd/oomd]] swap kill happens on this computer: a `Marked ... for killing` line in `journalctl -u systemd-oomd` whose reason is swap use above 90%.
- ## Situation
	- [[systemd/oomd]] has logged no kill in the journal's whole span, 2026-12-21 06:32 to 2026-12-28 13:30 EST, about 7 days, with the fleet running every day. Before that it killed agents on 2026-12-19 and 2026-12-20.
	- [dotfiles#850 · tmux scopes: memory limits by role, and agents left outside a scope get one](https://github.com/codekiln/dotfiles/pull/850) merged on 2026-12-20. It caps each worker at 8 GiB and keeps managers out of oomd's swap kill. It doesn't need a swapfile.
	- The computer's only swap is one 8 GiB [[zram]] device, using 1.8 GiB right now, with 31 GiB of RAM. The kernel command line has no `resume=`, and `/swap` doesn't exist, so [[Omarchy/Hibernation]] isn't set up.
	- The command `omarchy-hibernation-setup` has sat typed, without Enter, in the lower pane of the `ghi-844-oomd-protect-managers` window in the `dotfiles` session since 2026-12-20: `tmux switch-client -t '=dotfiles:ghi-844-oomd-protect-managers'`.
- ## Complication
	- oomd's swap kill fires when RAM and swap are both above 90% full. With 8 GiB the only swap, idle language servers and browsers keep zram nearly full, so on 2026-12-20 the swap half of that test was always met and a memory spike alone decided the kill.
	- The fix that helps that test is a disk swapfile, and making one needs codekiln's sudo password and changes how the computer boots. That makes it codekiln's call.
- ## Question
	- Run `omarchy-hibernation-setup` in that pane, or close the pane and leave swap as it is?
- ## Recommendation
	- Run it. It is the setup Omarchy's own zram config expects, it costs 31 GiB of a disk with 1.8 TB free, and `omarchy-hibernation-remove` undoes every part of it. With about 39 GiB of swap, oomd's swap test stops sitting half met, and pressure, not a full zram device, decides a kill.
	- It isn't urgent. The week with no kills says the scope limits from dotfiles#850 already do most of the work, so closing the pane is a reasonable choice too.
- ## Options
	- **Run it** in the lower pane: click it and press Enter.
		- It asks for codekiln's sudo password and shows two prompts: "Use 31Gi on boot drive to make hibernation available?", answer yes; "Reboot to enable hibernation?", answer no and reboot later.
		- It creates the btrfs subvolume `/swap` and `/swap/swapfile` the size of RAM, about 31 GiB, on the LUKS-encrypted root, so the swapfile is encrypted too. It appends the swapfile to `/etc/fstab` at priority 0, after backing `/etc/fstab` up, and turns it on at once. zram stays at priority 100, so the disk gets only what zram can't hold.
		- It sets `resume=/dev/mapper/root resume_offset=<n>` on the kernel command line through `omarchy-boot-cmdline`, writes `HOOKS+=(resume)` to `/etc/mkinitcpio.conf.d/omarchy_resume.conf`, installs a keyboard-backlight sleep hook, and rebuilds the boot image for systemd-boot. The computer sleeps in `deep` mode, so the s2idle RTC alarm setting is skipped.
		- Suspend: lid close and idle still suspend as now. The Omarchy menu gains Hibernate. A normal boot with no hibernation image ignores `resume=`.
		- OOM: swap grows from 8 to about 39 GiB. The swap kill then needs over 35 GiB of swap in use, so oomd acts on memory pressure, 60% stall for 10 s, as before. Cold pages that overflow to disk are slower to come back than zram's, and swappiness is 1, so that happens only once zram is full.
		- Undo: `omarchy-hibernation-remove` turns the swapfile off, deletes it and `/swap`, removes the fstab line, the hook and the kernel parameters, and rebuilds the boot image. It also needs sudo.
		- Risk: a boot-image rebuild that fails leaves the old image in place and the script says so; a wrong `resume_offset` only means a hibernation image won't resume. Reply **run**.
	- **Close it**: close the `ghi-844-oomd-protect-managers` window; nothing changes on the machine.
		- Swap stays at 8 GiB of zram, and oomd's swap test stays half met whenever zram is full. The scope limits from dotfiles#850 still stop a runaway worker at 8 GiB and keep managers out of swap kills.
		- No Hibernate in the menu. The command can be run any time later. Reply **close**.
- ## Evidence
	- `/proc/cmdline` on 2026-12-28: no `resume=`; `swapon --show`: only `/dev/zram0`, 8G, 1.8G used; `/sys/power/mem_sleep`: `s2idle [deep]`; `df -h /`: 1.8T free on `/dev/mapper/root`.
	- `journalctl -u systemd-oomd`: the journal starts 2026-12-21 06:32 and holds no `Marked ... for killing` line.
	- The scripts, read on 2026-12-28 from omarchy-settings: `/usr/share/omarchy/bin/omarchy-hibernation-setup` and `/usr/share/omarchy/bin/omarchy-hibernation-remove`.
	- The swap kill test, from oomd's log on 2026-12-20: "memory used (30239055872) / total (33487851520) and swap used (8589926400) / total (8589930496) being more than 90.00%".
	- The diagnosis and recommendation came from [the design of dotfiles#850](https://github.com/codekiln/dotfiles/blob/main/openspec/changes/archive/2026-12-20-protect-managers-from-oomd/design.md).
- ## My Decision
	- **Choice:**
	- **Reason:**
- ## Outcome
	-
