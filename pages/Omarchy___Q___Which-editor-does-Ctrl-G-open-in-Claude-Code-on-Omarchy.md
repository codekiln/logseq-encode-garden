logseq-entity:: [[Logseq/Entity/Question]]

- # Which editor does `Ctrl+G` open in [[Claude Code]] on [[Omarchy]]?
	- Asked [[2026-12-29 Tue]]. Omarchy facts were read from the installed Omarchy 4.6.1-1 (`omarchy version`) under `/usr/share/omarchy` and from pacman's `plain 0.4.2-1`. Check them after an upgrade.
	- ## [[AI Answer]]
		- **Short answer:** it was **Plain**, Omarchy's own small Qt text editor for config files, opened in its own window. `F1` in Plain shows "Every shortcut", which is the help you saw. To get [[nvim]] inline in the terminal, run `omarchy default editor nvim`.
		- **Why Plain opened**
			- Claude Code's `Ctrl+G` opens the prompt in `$VISUAL` or `$EDITOR`. In that session `VISUAL` was empty and `EDITOR` was `omarchy-launch-editor --inline`, which Omarchy sets in `/usr/share/omarchy/default/uwsm/default`.
			- `/usr/share/omarchy/bin/omarchy-launch-editor` reads one line from `~/.local/state/omarchy/defaults/editor`. That file did not exist on this machine, so the script falls back to `plain`.
			- With `--inline` and a Wayland display, the `plain` branch runs `plain -- <file>` and waits for the window to close. Only `--terminal`, or a session with no display, drops a window editor to `vi`.
			- Omarchy's own migration `1794341736.sh` writes `nvim` into that file, but only on installs that existed before Plain became the default. This was a fresh install, so it was skipped.
			- `pacman -Qi plain` says: "Omarchy's text editor for config files" (<https://github.com/omacom/plain>). Its README lists `F1` as "Every shortcut".
		- **Make `Ctrl+G` open Neovim in the terminal**
			- Run `omarchy default editor nvim`. It writes `nvim` into `~/.local/state/omarchy/defaults/editor`. The same choice is in the Omarchy menu under Setup > Defaults > Editor. `omarchy default editor` with no argument prints the current one.
			- After that, `omarchy-launch-editor --inline` runs `nvim -- <file>` in the calling terminal, so Claude Code's pane becomes Neovim until you quit. No change to `EDITOR` is needed.
			- Alternative: export `VISUAL=nvim` in the shell profile. Omarchy's `omarchy default editor` is the better fit, because it also moves every other launcher that calls `omarchy-launch-editor` (git commit, `sudoedit`, mime types).
		- **Does Claude Code read `VISUAL` before `EDITOR`?** Not confirmed by the official docs. [Agent view](https://code.claude.com/docs/en/agent-view) says `Ctrl+G` opens the prompt "in your `$VISUAL` or `$EDITOR`", and [Interactive mode](https://code.claude.com/docs/en/interactive-mode) calls it "your default text editor". Neither gives an order, nor says whether the value may carry arguments such as `--inline`. Observed here: with `VISUAL` empty and `EDITOR` set, `Ctrl+G` did launch through `omarchy-launch-editor`, so arguments in `EDITOR` were honoured. Third-party guides say `VISUAL` wins, but they are not official.
		- **Not verified:** that `Ctrl+G` opens Neovim after the change above. No setting was changed while researching this.
