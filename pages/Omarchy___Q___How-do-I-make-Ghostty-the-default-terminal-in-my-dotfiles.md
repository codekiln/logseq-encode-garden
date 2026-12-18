logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Omarchy/Q/How-should-my-dotfiles-fit-Omarchy]]

- # How do I make [[Ghostty]] the default terminal in [[Omarchy]] in my [[My/Dotfiles]]?
	- Asked [[2026-12-18 Fri]]. Omarchy facts on this page were read from the installed [[Omarchy/v/4/6/1]] (`omarchy version` prints `4.6.1-1`) under `/usr/share/omarchy`, with Ghostty 1.4.0 and xdg-terminal-exec 0.14.4 from pacman. Check them against the installed version after an upgrade.
	- ## [[AI Answer]]
		- **Short answer:** Omarchy's terminal choice is one file, `~/.config/xdg-terminals.list`, whose first entry is the desktop ID `com.mitchellh.ghostty.desktop`. In the dotfiles that means a chezmoi source `chezmoi/dot_config/xdg-terminals.list` applied only on Omarchy, plus `ghostty` in `chezmoi/dot_config/mise/tasks/omarchy/omarchy.packages` so `mise run omarchy:privileged` installs it. Without dotfiles, `omarchy default terminal ghostty` does both by hand.
		- **How Omarchy picks the terminal**
			- `SUPER + RETURN` is bound in `default/hypr/bindings/applications.lua` to `o.launch_terminal()`, which runs `omarchy-launch-terminal`, passing the active window's PID so the new terminal opens in the same directory.
			- `omarchy-launch-terminal` reads the first entry of `xdg-terminals.list`, checked in `~/.config` first, finds that ID's `.desktop` file, and starts its `Exec=` command directly. When the entry or the desktop file is something it can't parse simply, it falls back to `xdg-terminal-exec`, which reads the same list.
			- The session sets `TERMINAL=xdg-terminal-exec` in `default/uwsm/default`, so scripts and apps that open "the terminal" also follow the list.
			- Ghostty's own desktop file, `/usr/share/applications/com.mitchellh.ghostty.desktop`, carries the `X-TerminalArgDir=--working-directory=`, `X-TerminalArgExec=-e` and `X-TerminalArgAppId=--class=` keys these launchers need, so unlike foot and Alacritty it needs no replacement desktop file in `~/.local/share/applications`.
		- **What `omarchy default terminal ghostty` does**
			- It runs `omarchy-default-terminal ghostty`. If `ghostty` is missing it first runs `omarchy-install-terminal ghostty`, which installs the package with `omarchy-pkg-add` and copies Omarchy's Ghostty config from `/usr/share/omarchy/config/ghostty` to `~/.config/ghostty` when that folder doesn't exist.
			- It then overwrites `~/.config/xdg-terminals.list` with exactly these three lines:
				- ~~~
				  # Terminal emulator preference order for xdg-terminal-exec
				  # The first found and valid terminal will be used
				  com.mitchellh.ghostty.desktop
				  ~~~
			- A chezmoi source with the same three lines means running the Omarchy command later leaves the file unchanged, so `chezmoi status` stays clean.
		- **What to change in the dotfiles**
			- `chezmoi/dot_config/xdg-terminals.list` — the three lines above. Add `.config/xdg-terminals.list` to the macOS and WSL sections of `chezmoi/.chezmoiignore`; the generic Linux section already ignores every target first.
			- `chezmoi/dot_config/mise/tasks/omarchy/omarchy.packages` — add `ghostty`, with a comment saying which Brewfile line it covers or why there is none, as the omarchy-workstation-profile spec requires.
			- `~/.config/ghostty` — the Omarchy section of `chezmoi/.chezmoiignore` ignores it, and the spec scenario "Omarchy's terminal config is kept" requires an existing `~/.config/ghostty/config` to stay unchanged. Keep it that way: Omarchy's config loads the current Omarchy theme through `config-file = ?"~/.local/state/omarchy/current/theme/ghostty.conf"`, and the macOS config names `JetBrainsMono Nerd Font Mono`, a font family Omarchy doesn't install (it has `JetBrainsMono Nerd Font`).
			- A pacman install of Ghostty does not copy Omarchy's config the way `omarchy-install-terminal` does, so a new machine also needs a small chezmoi script that copies `/usr/share/omarchy/config/ghostty` to `~/.config/ghostty` when that folder is missing. Otherwise Ghostty opens without the Omarchy theme.
			- All three changes are in [codekiln/dotfiles pull request 686, feat(omarchy): make Ghostty the default terminal](https://github.com/codekiln/dotfiles/pull/686), for [issue 685](https://github.com/codekiln/dotfiles/issues/685); the script is `chezmoi/run_onchange_after_omarchy-ghostty-config.sh`.
		- **Where this machine stands**
			- Ghostty is already installed and `~/.config/xdg-terminals.list` already names it, written on 2026-12-17, so Super+Return opens Ghostty now. That was done by hand: neither file comes from the dotfiles yet.
			- `~/.config/ghostty/config` is Omarchy's copy with `font-size = 11` in place of Omarchy's `9`. That edit is not in the dotfiles either.
