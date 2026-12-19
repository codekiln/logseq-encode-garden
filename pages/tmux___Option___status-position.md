logseq-entity:: [[Logseq/Entity/Software/Option]]
see-also:: [[tmux/Option/status-right]], [[tmux/Option/status-left]]

- ### [`status-position`](https://man.openbsd.org/tmux#status-position)
	- A [[tmux]] session option that puts the [[tmux/Status Line]] at the `top` or the `bottom` of the window. The default is `bottom`.
	- [[Omarchy]]'s shipped `~/.config/tmux/tmux.conf` sets `status-position top`. See [[Omarchy/Incident/26/12/systemd-oomd-Killed-tmux-and-the-Restart-Changed-Its-Theme]].
	- ## Usage
		- ~~~sh
		  tmux show -g status-position
		  tmux set -g status-position bottom
		  ~~~
