logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Omarchy/Q/Is-there-a-screenshot-tool-for-Omarchy]]

- # How can a keyboard shortcut copy a screenshot of a [[tmux]] session, window or pane?
	- ## [[AI Answer]]
		- **Short answer:** for a whole tmux window, use Omarchy's screenshot keys: press `Super+Ctrl+Alt+C`, then `Enter`, and you get the Ghostty window that tmux is running in. For a single pane, I'd write a short script that runs [[grim]] and bind it to a [[tmux/Prefix]] key. tmux knows where each pane sits on the screen, so the script can ask tmux for that position and capture only that part. A tmux session shows one of its windows at a time, so a screenshot of the Ghostty window gets the window you're on plus the status line at the bottom, which names the session and lists its other windows. For the other windows' contents, copy their text.
		- I measured this on [[2026-12-18 Fri]] with [[Ghostty]] (font size 11, window padding 14), tmux 3.8a, and [[Hyprland]] on [[Omarchy/v/4/6/1]], with one monitor at scale 1.
		- ### Your options
			- | Option | What you get | Keys | Setup |
			  | --- | --- | --- | --- |
			  | Omarchy screenshot, window mode | the Ghostty window, with the tmux status line and every pane | `Super+Ctrl+Alt+C`, then `Enter` | none |
			  | A [[grim]] script for the focused window | the same, with one key | one tmux binding | a two-line script |
			  | Omarchy screenshot, region | whatever you drag across, such as one pane | `Super+Ctrl+Alt+C`, then drag | none, but you need the mouse |
			  | A [[grim]] script run from tmux | one pane, without its borders | one tmux binding | a short script |
			  | `tmux capture-pane` piped to `wl-copy` | the pane's text | one tmux binding | none |
			  | `tmux capture-pane` piped to an image renderer such as charmbracelet's `freeze` | the pane's text drawn as an image, even when the pane is off screen | one tmux binding | install a renderer |
		- ### 1. A whole window: Omarchy's screenshot keys
			- Press `Super+Ctrl+Alt+C` ([[Key/Super]], [[Key/Control]], [[Key/Alt]], [[Key/C]]) to start `omasnap`, Omarchy's screenshot program. Press `Enter` and it captures the highlighted window, which is Ghostty. It copies the image to the clipboard and saves a file.
			- It captures the terminal window: every pane of the tmux window you're on, plus the status line, such as `[gardens] 0:ls-encode* 1:lsg- 2:valheim`, with the session name and the names of its other windows.
			- To do it with one key and no `Enter`, bind a script that asks Hyprland for the focused window's position and size and passes them to [[grim]]. Tested on [[2026-12-18 Fri]]: the image had the whole window and the status line.
				- ~~~bash
				  #!/usr/bin/env bash
				  # tmux-window-shot: copy a PNG of the focused window, such as Ghostty running tmux.
				  set -euo pipefail
				  geometry=$(hyprctl activewindow -j | jq -r '"\(.at[0]),\(.at[1]) \(.size[0])x\(.size[1])"')
				  grim -g "$geometry" - | wl-copy --type image/png
				  ~~~
			- In `tmux.conf`, `bind W run-shell tmux-window-shot` runs it with `prefix W`, which your config doesn't use yet.
		- ### 2. One pane: a [[grim]] script
			- tmux reports each pane's position and size in character cells (`#{pane_left}`, `#{pane_top}`, `#{pane_width}`, `#{pane_height}`), and the size of the whole terminal in cells (`#{client_width}`, `#{client_height}`). `hyprctl activewindow -j` reports the Ghostty window's position and size in pixels. Ghostty draws whole cells inside its padding, so the script divides the space inside the padding by the number of cells to get one cell's size in pixels, rounded down. From there it works out the pane's rectangle in pixels and passes it to grim with `-g`.
			- I tried it once on the left pane of a 185 × 44 terminal. The script computed `26,78 460x924`, and the image matched the pane to within a few pixels.
			- The script, `tmux-pane-shot`:
				- ~~~bash
				  #!/usr/bin/env bash
				  # Copy a PNG of one tmux pane. The padding values match Ghostty's config.
				  set -euo pipefail
				  pane="${1:-$TMUX_PANE}"
				  pad_x=14 pad_y=14
				  read -r wx wy ww wh < <(hyprctl activewindow -j | jq -r '"\(.at[0]) \(.at[1]) \(.size[0]) \(.size[1])"')
				  read -r cols rows left top w h < <(tmux display -p -t "$pane" \
				    '#{client_width} #{client_height} #{pane_left} #{pane_top} #{pane_width} #{pane_height}')
				  cw=$(( (ww - 2 * pad_x) / cols )) ch=$(( (wh - 2 * pad_y) / rows ))
				  grim -g "$(( wx + pad_x + left * cw )),$(( wy + pad_y + top * ch )) $(( w * cw ))x$(( h * ch ))" - | wl-copy --type image/png
				  ~~~
			- To run it with `prefix S`, which your config doesn't use yet, add this to `tmux.conf`: `bind S run-shell "tmux-pane-shot '#{pane_id}'"`.
			- **Limits:** Ghostty has to be the focused window, because the script asks Hyprland for the focused window. If you change the monitor scale, Ghostty's padding or the font, the numbers in the script go wrong. To capture a pane at full size, zoom it first with `prefix z`.
		- ### 3. Text instead of an image
			- `bind Y run-shell "tmux capture-pane -p -J -t '#{pane_id}' | wl-copy"` copies the text you can see in the pane, with wrapped lines joined back together. Add `-S -` to copy the whole scrollback history too.
			- To copy a whole window, run that once for each pane that `tmux list-panes -F '#{pane_id}'` lists. For a whole session, add `-s` to `list-panes`.
			- Text is often more useful than an image when you're pasting into an AI agent or the garden: you can search it and quote it, and it costs fewer tokens.
		- ### 4. Text drawn as an image
			- `tmux capture-pane -p -e` keeps the colors. A renderer such as charmbracelet's `freeze` can turn that output into a PNG that looks like a terminal, for any pane, even one that isn't on screen. `freeze` isn't installed on this machine.
		- ### What I'd do
			- Use `prefix W` with the window script for a whole window and its status line (or Omarchy's screenshot keys until it's set up), `prefix S` with the grim script for one pane, and `prefix Y` for text. The three tmux bindings would go in your dotfiles' `tmux.conf`, and the two scripts next to your other tmux scripts.
		- **Sources:** `omasnap --help` and `/usr/share/omarchy/default/hypr/bindings/utilities.lua` on Omarchy 4.6.1; `tmux list-keys -T prefix` for the free keys; the test capture described above.
