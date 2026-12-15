logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[tmux/session/Picker/Order]]

- # Is there an easy way to reorder the sessions in the [[tmux/session/Picker]], so the sessions I want get the first shortcut keys when I press [[tmux/Prefix]] `w`?
	- ## [[AI Answer]]
		- **Short answer:** you can't drag a session up or down, but you can change the sort. Press `O` in the picker until it says `activity`, and your most recently used sessions move to the top and take the first shortcut keys. To make that the default, rebind `w` with `-O activity`.
		- [[Answer/Official]] from the [tmux manual, `choose-tree`](https://man.openbsd.org/tmux#choose-tree): "`-O` specifies the initial sort order: one of `index`, `name`, `activity` (time) or `z`."
		- **Why the order changed today.** `<prefix> w` runs `choose-tree -Zw`, which sorts by `index`. For sessions, [[tmux/session/Picker/Order/index]] is the internal session ID (`$0`, `$1`, …), which follows the order the sessions were created. After the `tmux-resurrect` or `tmux-continuum` plugin restores sessions, the creation order is the restore order, which follows the session names, not how much you use them. On 2026-12-15 the IDs ran `$0 garden`, `$1 dot-tend`, `$2 work`, `$3 gs-gl2gh-service-template-follow-up`, `$4 saie-staff-ai-enablement`, `$5 sitesync`.
		- **Three ways to get the order you want**
			- **Use the most recent first, for now.** In the picker, press `O` to cycle `index` → `name` → `activity` → `z`, and `r` to reverse. The choice lasts until you close the picker.
			- **Make it the default.** Add this line to the tmux config and reload it:
				- ~~~
				  bind w choose-tree -Zw -O activity
				  ~~~
				- The session you're in and the one you just left then hold the top two shortcut keys. Sessions you haven't touched for a while sink to the bottom.
			- **Fix the order by hand.** Use `-O name` in that line and rename the sessions you care about with a sortable prefix, such as `<prefix> $` to rename `garden` to `1-garden` and `work` to `2-work`. The order then stays the same however recently you used each session.
		- **Hide the ones you don't want.** `-f` filters the list with a format. For example, `-f '#{!=:#{session_name},dot-tend}'` leaves `dot-tend` out of the picker. Press `c` inside the picker to clear a filter.
		- Session IDs can't be renumbered: `move-window` and `renumber-windows` change window numbers, but nothing changes a session's ID short of killing and recreating it.
