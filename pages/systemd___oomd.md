logseq-entity:: [[Logseq/Entity/Software/Feature]]
see-also:: [[Omarchy/Incident/26/12/systemd-oomd-Killed-tmux-and-the-Restart-Changed-Its-Theme]], [[Omarchy/Incident/26/12/systemd-oomd-Killed-Idle-Managers-Before-the-Growing-Worker]]

- [`systemd-oomd`](https://www.freedesktop.org/software/systemd/man/latest/systemd-oomd.service.html) is the [[systemd]] service that ends processes before the kernel runs out of memory. It watches memory pressure and swap use, and when a limit is passed it kills a whole cgroup, such as one app's scope, rather than one process.
- On [[Omarchy]], each app launched from Hyprland gets its own scope, such as `app-Hyprland-foot-<id>.scope`. A program started from a terminal, such as a [[tmux]] server, stays in that terminal's scope, so oomd kills it along with the terminal.
- oomd picks the scope using the most swap, not the one growing fastest, so a long-lived idle scope can die before the one filling memory, as in [[Omarchy/Incident/26/12/systemd-oomd-Killed-Idle-Managers-Before-the-Growing-Worker]].
- See what it killed: `journalctl -u systemd-oomd`.
