logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Omarchy/Q/Which-editor-does-Ctrl-G-open-in-Claude-Code-on-Omarchy]], [[Omarchy/Q/How-do-I-make-Ghostty-the-default-terminal-in-my-dotfiles]]

- # How do I set [[Omarchy]]'s default editor (`Super + Shift + N`) from my [[My/Dotfiles]]?
	- Asked [[2026-12-29 Tue]], from a note on [[Omarchy/Manual/Coming-From-Mac-or-Windows]]. Read from the installed Omarchy 4.6.1-1 under `/usr/share/omarchy`. Nothing was changed or applied while researching.
	- ## [[AI Answer]]
		- **Short answer:** yes. The choice is one line in `~/.local/state/omarchy/defaults/editor`, but write it by running `omarchy default editor nvim` from a chezmoi `run_onchange_` script, not by templating the file. The command also does a second job a plain file would skip.
		- **What the setting is**
			- `omarchy-default-editor` with no argument reads `~/.local/state/omarchy/defaults/editor` and prints it, or `plain` when the file is missing. With an argument (`plain`, `code`, `cursor`, `zed`, `sublime_text`, `helix`, `vim`, `emacs`, `nvim`) it installs the editor if absent, writes the name to that file, and runs `omarchy-cmd-editor-mimetypes`.
			- `omarchy-cmd-editor-mimetypes` points every text MIME type in `~/.config/mimeapps.list` at `omarchy-launch-editor.desktop`, so Files and other apps follow the choice. A dotfile that only wrote the state file would leave those types alone.
			- `Super + Shift + N` is `o.bind("SUPER + SHIFT + N", "Editor", { omarchy = "editor" })` in `default/hypr/bindings/applications.lua`; `omarchy-launch-editor` reads the same state file, as does `Ctrl+G` in Claude Code.
		- **What to put in the dotfiles**
			- A `chezmoi/run_onchange_after_omarchy-default-editor.sh` script, ignored off Omarchy in `chezmoi/.chezmoiignore` as the other `omarchy-*.sh` scripts are, that runs `omarchy default editor nvim`. It is safe to repeat: if `nvim` exists it only rewrites the file and the MIME list.
			- Same shape as the Ghostty answer: [[Omarchy/Q/How-do-I-make-Ghostty-the-default-terminal-in-my-dotfiles]].
		- **Why not track the file itself:** `~/.local/state` is state, not config, and Omarchy rewrites it. Tracking it would not run the MIME step.
		- **Not verified:** the script above was not written or run, and I did not check the dotfiles repository for an existing editor setting.
