logseq-entity:: [[Logseq/Entity/Software/Project]]

- # [Hyprland](https://hypr.land)
	- [hyprwm/Hyprland](https://github.com/hyprwm/Hyprland) — 40,980 [[GitHub/Star]]s as of [[2026/12/14]]
	- A tiling compositor for [[Wayland]]: it draws every window, places windows side by side instead of overlapping them, and passes keyboard and mouse input to the window in front. Key bindings, animations and window rules are set in its config files.
	- Written in [[c++]].
	- The compositor of [[Omarchy]], which sets its bindings in `~/.config/hypr/bindings.lua` (version 0.57.2 as of [[Omarchy/v/4/6/1]]).
	- Each window has a class that rules and launchers match on; an [[Omarchy/Web-App]] window's class is named after its URL, such as `chrome-open.spotify.com__-Default`.
