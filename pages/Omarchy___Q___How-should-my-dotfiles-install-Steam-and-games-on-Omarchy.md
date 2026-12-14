logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Omarchy/Q/How-should-my-dotfiles-fit-Omarchy]]

- # How should my [[My/Dotfiles]] install [[Steam]] and games on [[Omarchy]]?
	- Asked [[2026-12-14 Mon]] in [[Omarchy/Log/26/12/14-Mon]], on [[My/Computer/Desktop]]. Every Omarchy fact below was read from the installed package, `omarchy 4.6.1-1` ([[Omarchy/v/4/6/1]]), under `/usr/share/omarchy`.
	- ## [[AI Answer]]
		- **Short answer:** let Omarchy install Steam, and keep games out of the dotfiles. The dotfiles at most call Omarchy's own installer, `omarchy-install-gaming-steam`, from a sudo-gated [[mise/Task]] like the existing `omarchy:privileged` task. They shouldn't list `steam` in a pacman package list of their own.
		- **What Omarchy's installer does** (`bin/omarchy-install-gaming-steam`)
			- It needs sudo, and first runs `omarchy-install-gaming-gpu-lib32`, which picks the 32-bit graphics driver for the GPU: `lib32-vulkan-intel`, `lib32-vulkan-radeon`, or `lib32-nvidia-utils` and `nvidia-prime` on NVIDIA cards with GSP (the 580xx variants on older ones).
			- The order matters. Steam depends on the virtual package `lib32-vulkan-driver`, and `pacman --noconfirm` would otherwise pick `lib32-nvidia-utils` on any machine.
			- Then `omarchy-pkg-add steam`, which installs only what's missing and is safe to run again, and finally it launches Steam.
			- Omarchy's pacman configuration already enables `[multilib]`, which Steam's 32-bit libraries come from, so the dotfiles don't need to touch `/etc/pacman.conf`.
		- **On this machine** — an NVIDIA RTX 3070 Ti with GSP, `[multilib]` enabled, Steam not installed yet. The installer would add `lib32-nvidia-utils`, `nvidia-prime` and `steam`.
		- **Omarchy's menu covers the rest** — Install > Gaming has Steam, Lutris, Heroic, RetroArch, Minecraft, Battle.net, Epic, GeForce NOW, Xbox Cloud, Moonlight, controllers, and Gaming Tools (MangoHud, Gamescope, GameMode). Each entry has a matching `omarchy-install-gaming-*` script and a Remove entry. Omarchy's Hyprland rules float the Steam window and tag game windows.
		- **How the dotfiles install packages on Omarchy today**
			- No Homebrew on Omarchy; pacman owns mise and its apps.
			- Packages that need sudo go through one task, `omarchy:privileged`: Omarchy only, a terminal required, it exits without sudo when nothing is missing, then runs `sudo pacman -S --needed --noconfirm`. `mise run update` warns while something is missing.
			- [[chezmoi]] `run_*` scripts do no sudo work on Omarchy.
			- Nothing in the dotfiles mentions Steam, multilib or games yet.
		- **Two ways to fit Steam in**
			- **Do nothing in the dotfiles.** Install Steam once from Omarchy's menu. This matches [[Omarchy/Q/How-should-my-dotfiles-fit-Omarchy]]: what Omarchy owns stays with Omarchy.
			- **A separate `omarchy:gaming` task** that exits without sudo when `pacman -Q steam` succeeds, and otherwise runs `omarchy-install-gaming-steam` (and `omarchy-install-gaming-tools` if wanted). Keep it apart from `omarchy:privileged`, because gaming is optional on a workstation and the installer opens Steam at the end. Don't run it from a chezmoi `run_once` script, since it needs sudo and a terminal.
			- Copying the installer's package list into the dotfiles is the option to avoid: the GPU-specific driver logic would drift as Omarchy changes.
		- **Games stay out of the dotfiles**
			- Steam downloads games per account into `~/.local/share/Steam`. chezmoi shouldn't manage `~/.steam` or `~/.local/share/Steam`.
			- `omarchy-remove-gaming-steam` deletes those folders, and every downloaded game with them.
			- Windows games run through Proton, turned on under Steam Play in Steam's Compatibility settings. Epic and GOG games go through Heroic or Lutris from Omarchy's menu. Per-game launch options such as `gamemoderun mangohud %command%` are set inside Steam.
		- **Not confirmed** — Proton and Steam Play behavior come from general knowledge, not a source checked today. How the installer behaves without a terminal is untested. Whether gaming should be a standing part of this machine's setup or a one-off is still open.
