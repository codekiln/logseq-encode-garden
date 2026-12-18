logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Omarchy/Q/Is-there-a-screenshot-tool-for-Omarchy]]

- # How can a keyboard shortcut copy a screenshot of a [[tmux]] session, window or pane?
	- ## [[AI Answer]]
		- **Short answer:** a window works today with Omarchy's screenshot keys. A pane needs a small `grim` script bound to a [[tmux/Prefix]] key, which tmux can feed the pane's position. A whole session can't be one picture, because only one tmux window is on screen at a time; copy its text instead.
		- Measured on [[2026-12-18 Fri]] with [[Ghostty]] (font size 11, window padding 14), tmux 3.8a, [[Hyprland]] on [[Omarchy/v/4/6/1]], one monitor at scale 1.
		- ### Options, by what they capture
			- | Option | Captures | Keys | Needs |
			  | --- | --- | --- | --- |
			  | Omarchy screenshot, window mode | the tmux window as shown, borders and status line included | `Super+Ctrl+Alt+C`, then `Enter` | nothing |
			  | Omarchy screenshot, region | any part of the screen, such as one pane, by dragging | `Super+Ctrl+Alt+C`, then drag | the mouse |
			  | `grim` script from tmux | exactly one pane, no borders | one tmux binding | a script |
			  | `tmux capture-pane` to `wl-copy` | a pane's text, history included if asked | one tmux binding | nothing |
			  | `capture-pane` piped to an image renderer such as charmbracelet's `freeze` | a pane as a styled image, even when it is off screen | one tmux binding | a renderer, not installed here |
		- ### 1. A window: Omarchy's screenshot keys
			- `Super+Ctrl+Alt+C` ([[Key/Super]], [[Key/Control]], [[Key/Alt]], [[Key/C]]) starts `omasnap`. `Enter` takes the highlighted window, which is the Ghostty window holding tmux. The image goes to the clipboard and is saved.
			- No setup, but it captures the terminal window, not a tmux window by itself: the status line and every pane come along.
		- ### 2. One pane: `grim` with tmux's pane geometry
			- tmux knows each pane's position in cells (`#{pane_left}`, `#{pane_top}`, `#{pane_width}`, `#{pane_height}`) and the client's size (`#{client_width}`, `#{client_height}`). `hyprctl activewindow -j` gives the terminal window's position and size in pixels. Ghostty draws whole cells inside its padding, so the cell size is the padded inner size divided by the client size, rounded down.
			- Tested once for the left pane of a 185×44 client: the region `26,78 460x924` from that arithmetic matched the pane in the image to within a few pixels.
			- A script, `tmux-pane-shot`, along those lines:
				- ~~~bash
				  #!/usr/bin/env bash
				  # Copy a PNG of one tmux pane. Ghostty's padding comes from its config.
				  set -euo pipefail
				  pane="${1:-$TMUX_PANE}"
				  pad_x=14 pad_y=14
				  read -r wx wy ww wh < <(hyprctl activewindow -j | jq -r '"\(.at[0]) \(.at[1]) \(.size[0]) \(.size[1])"')
				  read -r cols rows left top w h < <(tmux display -p -t "$pane" \
				    '#{client_width} #{client_height} #{pane_left} #{pane_top} #{pane_width} #{pane_height}')
				  cw=$(( (ww - 2 * pad_x) / cols )) ch=$(( (wh - 2 * pad_y) / rows ))
				  grim -g "$(( wx + pad_x + left * cw )),$(( wy + pad_y + top * ch )) $(( w * cw ))x$(( h * ch ))" - | wl-copy --type image/png
				  ~~~
			- Bound in `tmux.conf`, for example to `prefix S`, which is free in this config: `bind S run-shell "tmux-pane-shot '#{pane_id}'"`.
			- **Limits:** the terminal has to be the focused window, because the script reads `hyprctl activewindow`. A monitor scale other than 1, or a change to Ghostty's padding or font, changes the arithmetic. Zoom the pane first with `prefix z` to capture it at full size.
		- ### 3. Text instead of pixels
			- `bind Y run-shell "tmux capture-pane -p -J -t '#{pane_id}' | wl-copy"` copies the visible text of the pane, with wrapped lines joined. Add `-S -` to start from the beginning of the history.
			- For a whole window, run it for each pane: `tmux list-panes -F '#{pane_id}'`. For a whole session, add `-s` to `list-panes`.
			- Text is often more useful than a picture when the copy is going to an AI agent or into the garden: it can be searched and quoted, and it costs fewer tokens than an image.
		- ### 4. A styled image of text
			- `tmux capture-pane -p -e` keeps the colors as escape codes. A renderer such as charmbracelet's `freeze` turns that into a PNG that looks like a terminal, for any pane, even one that is not on screen. `freeze` isn't installed on this machine.
		- ### Recommendation
			- Use Omarchy's screenshot keys for a whole window, `prefix S` with the `grim` script for one pane, and `prefix Y` for text. The two tmux bindings belong in the dotfiles' `tmux.conf`, with the script beside the other tmux tasks.
		- **Sources:** `omasnap --help` and `/usr/share/omarchy/default/hypr/bindings/utilities.lua` on Omarchy 4.6.1; `tmux list-keys -T prefix` for free keys; the measured capture above.
