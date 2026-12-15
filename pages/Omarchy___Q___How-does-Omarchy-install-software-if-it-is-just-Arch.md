logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Omarchy/Q/How-should-my-dotfiles-fit-Omarchy]]

- # How does [[Omarchy]] install software, if it is just [[Linux/Distro/Arch]]?
	- Asked [[2026-12-14 Mon]] in [[Omarchy/Log/26/12/14-Mon]], after learning that Omarchy's Spotify app comes from an `omarchy` repository, and noticing that mise shows up everywhere. Read from `/etc/pacman.conf`, `pacman -Sl` and `/etc/mise/conf.d/` on [[Omarchy/v/4/6/1]].
	- ## [[AI Answer]]
		- **Short answer:** Omarchy is Arch plus one more [[pacman]] repository. Omarchy publishes its own [[Package/Repository]], `omarchy`, and lists it ahead of Arch's, so pacman installs Omarchy's packages and Arch's from the same command. Omarchy itself uses mise only for programming-language runtimes that you choose to install.
		- **The repositories pacman reads**, in order, from `/etc/pacman.conf`:
			- `[omarchy]` at `https://pkgs.omarchy.org/stable/$arch`, built and signed by Omarchy (packager `Omarchy <pkgs@omarchy.org>`).
			- `[core]`, `[extra]` and `[multilib]`, Arch's own, from the mirrors in `/etc/pacman.d/mirrorlist`.
		- **What the `omarchy` repository carries** — about 420 packages:
			- Omarchy itself, as packages: `omarchy` and `omarchy-settings` are version 4.6.1, and an Omarchy update is a pacman upgrade.
			- Apps Arch's official repositories don't have, mostly proprietary ones that Arch users usually build from the AUR: `spotify`, `google-chrome`, `1password`, and the AUR helper `yay`.
			- Omarchy's own builds of packages Arch also has, such as `hyprland` and `ghostty`. Because `[omarchy]` comes first, pacman picks Omarchy's build.
		- **Where mise comes in**
			- `/etc/mise/conf.d/omarchy-tools.toml` says Omarchy declares no mise tools: "runtimes are set up from Install > Development, and every other tool is a package."
			- Install > Development runs `omarchy-install-dev-env`, which uses `mise use --global` for language runtimes such as Node, Ruby and PHP.
			- The long list of mise tools on this machine comes from [[My/Dotfiles]] (`~/.config/mise/config.toml`), not from Omarchy.
		- **What it means for the dotfiles** — on Omarchy every app is a pacman package, from either Omarchy's repository or Arch's, so declaring an app means listing its pacman package. [[apt]] and [[snap]] instructions written for other distributions don't apply.
