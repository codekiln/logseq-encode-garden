logseq-entity:: [[Logseq/Entity/Software/Feature]]
see-also:: [[systemd/oomd]], [[systemd]], [[nvim/Decision/Memory-Cap-for-Neovim-Scopes]]

- `MemoryMax=` is a [[systemd]] resource-control setting on a unit, such as a scope, that sets the most memory the unit's processes may use together. It is the cgroup v2 `memory.max` file. Documented in [systemd.resource-control(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html#MemoryMax=bytes).
- When the unit reaches it and the kernel can't reclaim enough, the kernel's OOM killer runs inside that unit alone and kills its largest process. Nothing outside the unit is touched. The kill is logged in `journalctl -k` as `oom-kill:constraint=CONSTRAINT_MEMCG`.
- `MemoryHigh=` is its softer partner: past it the kernel throttles the unit and kills nothing. `MemoryMax=infinity`, the default, sets no cap.
- [[systemd/oomd]] is a separate killer: it watches pressure and swap across a whole slice, and picks a unit to kill from all of its members.
- In codekiln's dotfiles, `tmux:ai-lazyvim` starts each agent and each [[nvim]] in a scope whose `MemoryMax` is set by role in [chezmoi/dot_config/mise/tasks/tmux/_scope.sh](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/mise/tasks/tmux/_scope.sh).
