logseq-entity:: [[Logseq/Entity/Article]]
created-by:: [[Omarchy]]
source-link:: https://omarchy.org/manual/coming-from-mac-or-windows/
readwise-link:: https://read.readwise.io/read/01ma5nyw9xpbytj5j4et6m6qwa

- # [Coming From Mac or Windows](https://omarchy.org/manual/coming-from-mac-or-windows/)
	- A chapter of the [[Omarchy/Doc]] manual that maps Mac and Windows habits onto [[Omarchy]]. Everything starts from one key: `Super` is the Windows key, and the Command key on a Mac keyboard.
	- ## Summary
		- `Super + Space` is the Spotlight, Raycast or Start-menu reflex; it opens the Omarchy menu. `Super + Alt + Space` shows all apps, like Launchpad. `Super + K` lists every binding.
		- Windows tile and never overlap. `Super + T` floats the active one. `Super + 1/2/3/4` jumps to a workspace; `Super + Shift + 1/2/3/4` sends the window there.
		- `Super + C`, `Super + X`, `Super + V` copy, cut and paste everywhere, terminal included. Clipboard history is on `Super + Ctrl + V`.
		- Settings live in text files; *Update > Omarchy* updates the system after a snapshot; software comes from a package manager; closing a window quits the app.
	- ## Highlights and notes
		- Workspaces will feel familiar: they're macOS Spaces or Windows virtual desktops, except you'll actually use them, because `Super + 1/2/3/4` jumps straight to one and `Super + Shift + 1/2/3/4` sends the active window there.
		- your Win + V clipboard history lives on `Super + Ctrl + V`, and it holds images as well as text. See [unified clipboard & history](https://omarchy.org/manual/unified-clipboard-history/).
		- AirDrop LocalSend, via `Super + Ctrl + S` - see [GUIs](https://omarchy.org/manual/guis/)
		- Notification history on `Super + Shift + Alt + ,`
		- Automatic [system snapshots](https://omarchy.org/manual/system-snapshots/) on every update
		- Google Chrome on `Super + Shift + Return`; pick another under *Setup > Defaults > Browser* - see [browsers](https://omarchy.org/manual/browsers/)
			- [[My Note]] why doesn't Google Chrome show up in the `Super + K` keybindings menu when I search for Google Chrome?
				- Answered on [[Omarchy/Q/Why-doesnt-Google-Chrome-show-up-when-I-search-for-it-in-the-Super-K-keybindings-menu]].
		- Omaview for pictures, video and music, Document Viewer for PDFs - see [GUIs](https://omarchy.org/manual/guis/)
		- Files, on `Super + Shift + F` - see [GUIs](https://omarchy.org/manual/guis/)
			- [[My Note]] I wasn't familiar with the Files app. Is this an Arch thing? it's like yazi.
				- ## [[AI Answer]]
					- **Short answer:** no, it is not an Arch thing. It is Omarchy's own file manager, a Qt app named Folio. It is like [[yazi]] in being keyboard-first, but it is a graphical window, not a terminal UI.
					- Asked [[2026-12-29 Tue]]. Read from the installed Omarchy 4.6.1-1 (`omarchy version`) and pacman. Check after an upgrade.
					- `pacman -Qi folio` says: "Files: Omarchy's file manager, quiet, keyboard-first and following the theme", at <https://github.com/omacom/folio>, MIT licence, version 0.8.7-1. It is a separate package from `omarchy`, built on Qt 6.
					- `Super + Shift + F` is bound in `/usr/share/omarchy/default/hypr/bindings/applications.lua` as `o.bind("SUPER + SHIFT + F", "File manager", ...)`, which runs `omarchy-launch-files`, which runs `uwsm-app -- folio`. `Super + Alt + Shift + F` ("File manager (cwd)") opens it in the focused terminal's directory.
					- Arch itself ships no default file manager, so nothing about this comes from Arch. The `omarchy-launch-nautilus` scripts are still in `bin/`, which suggests Nautilus was the file manager before Folio (inferred, not checked).
		- Updates come through one command - *Update > Omarchy* - that updates Omarchy itself and every package on the system, taking a snapshot first. No per-app updaters nagging you at random. See [updates](https://omarchy.org/manual/updates/).
		- TextEdit / Notepad Plain, on `Super + Shift + N`; pick another under *Setup > Defaults > Editor*
			- [[My Note]] Surely, there must be a way to define this in my dotfiles.
				- Answered on [[Omarchy/Q/How-do-I-set-Omarchys-default-editor-from-my-dotfiles]]. Related: [[Omarchy/Q/Which-editor-does-Ctrl-G-open-in-Claude-Code-on-Omarchy]] explains why Plain opens, and how `omarchy default editor nvim` changes it.
	- ## Links
		- [[Omarchy/Doc]], [[Omarchy/Web-App]], [[Omarchy/Q/How-is-the-native-ChatGPT-desktop-app-installed-and-run-on-Omarchy]]
