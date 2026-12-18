logseq-entity:: [[Logseq/Entity/Software/Project]]

- # [grim](https://gitlab.freedesktop.org/emersion/grim)
	- A command-line screenshot program for [[Wayland]]. It captures the whole screen, one monitor, or a rectangle you give it with `-g "x,y widthxheight"`, and writes a PNG to a file, or to standard output with `-`.
	- Written in [[C]].
	- [[Omarchy]] installs it; version 1.5.0 on [[2026-12-18 Fri]].
	- `grim -g "26,78 460x924" - | wl-copy` copies that rectangle of the screen to the clipboard as an image.
