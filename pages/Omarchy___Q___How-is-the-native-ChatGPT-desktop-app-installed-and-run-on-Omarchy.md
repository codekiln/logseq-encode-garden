logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[ChatGPT/Dot/Q/How-can-personal-coding-projects-be-declared-once-across-machines]], [[Omarchy/Q/How-does-Omarchy-install-software-if-it-is-just-Arch]]

- # How is the native [[ChatGPT/App/Desktop]] installed and run on [[Omarchy]], as distinct from Omarchy's ChatGPT [[Omarchy/Web-App]]?
	- Asked [[2026-12-29 Tue]], as part of [[ChatGPT/Dot/Q/How-can-personal-coding-projects-be-declared-once-across-machines]], which needs a bootstrap that installs the ChatGPT desktop app on each OS. Covers: the two install routes, the duplicate ChatGPT launcher, what a system upgrade does to the app, what a dot can do on a Linux computer, and an install a dotfiles task can repeat safely.
	- ## [[AI Answer]]
		- **Short answer:** on Omarchy, install Omarchy's own package, `openai-codex-desktop`, with **Install > AI > Desktop > ChatGPT** or `omarchy install ai chatgpt`. It is OpenAI's Linux build, repackaged by Omarchy from OpenAI's Debian repository, and `omarchy update` keeps it current. OpenAI's Arch script installs a different package, `chatgpt-bin`, from OpenAI's own pacman repository. The two packages conflict, so a machine has one or the other. Omarchy also ships a ChatGPT web app that opens chatgpt.com, and since 2026-11-14 a machine with the desktop app shows two ChatGPT entries in the launcher; removing the web app's launcher fixes that.
		- Sources were read on 2026-12-29: OpenAI's docs from the Markdown copies [learn.chatgpt.com](https://learn.chatgpt.com/llms.txt) serves, and Omarchy's source at [omacom/omarchy@9b03269](https://github.com/omacom/omarchy/tree/9b03269c88f43ac3ed5ff91a51759536b1b02e24) on its default branch, `quattro`, after the v4.6.3 release. Nothing here was installed or run on an Omarchy machine.
		- ### Two packages of the same app
			- **OpenAI's route: `chatgpt-bin` from `[openai-chatgpt]`.** [[Answer/Official]] from [ChatGPT desktop app for Linux](https://learn.chatgpt.com/docs/linux/linux-app): the preview supports "Arch Linux (current, fully updated rolling releases)" on x64 and ARM64, installed with:
				- ~~~sh
				  curl --proto '=https' --tlsv1.2 -fL -o install-arch.sh \
				    https://persistent.oaistatic.com/codex-app-prod/linux/install-arch.sh
				  sudo bash install-arch.sh
				  ~~~
				- The page says the script "configures the signed OpenAI package repository, and installs ChatGPT. Installation performs a full system upgrade and prompts for confirmation." Later updates come from `sudo pacman -Syu`.
				- Reading the [script](https://persistent.oaistatic.com/codex-app-prod/linux/install-arch.sh) itself: it checks the repository key's fingerprint (`3BFA0E4AE8B8CC16A2D9BA684A3B4A566C4660E4`) and the signatures, writes `/etc/pacman.d/openai-chatgpt.conf` with a `[openai-chatgpt]` section, appends `Include = /etc/pacman.d/openai-chatgpt.conf` to `/etc/pacman.conf`, and ends with `pacman -Syu --needed chatgpt-bin`. It refuses to run without root or with arguments, and stops if `openai-chatgpt.conf` exists with different contents.
				- The [repository index](https://persistent.oaistatic.com/codex-app-prod/linux/arch/x86_64/openai-chatgpt.db) lists `chatgpt-bin 26.1218.102019-1`, built 2026-12-28, which `provides` and `conflicts` with `chatgpt`. Its [file list](https://persistent.oaistatic.com/codex-app-prod/linux/arch/x86_64/openai-chatgpt.files) installs `/usr/bin/chatgpt`, `/usr/lib/chatgpt/`, an AppArmor profile and `/usr/share/applications/chatgpt.desktop`.
				- An unrelated [AUR package named chatgpt-bin](https://aur.archlinux.org/packages/chatgpt-bin) is a command-line chat client at version 1.3.5. The AUR also has [chatgpt-desktop](https://aur.archlinux.org/packages/chatgpt-desktop), a community repackaging of OpenAI's binary.
			- **Omarchy's route: `openai-codex-desktop` from `[omarchy]`.** [`bin/omarchy-install-ai-chatgpt`](https://github.com/omacom/omarchy/blob/9b03269c88f43ac3ed5ff91a51759536b1b02e24/bin/omarchy-install-ai-chatgpt) runs `omarchy-pkg-add-curated openai-codex-desktop`, then opens `/usr/bin/chatgpt`. The [Omarchy manual's AI page](https://omarchy.org/manual/ai/) lists "the ChatGPT desktop app" under **Install > AI > Desktop**.
				- The [PKGBUILD](https://github.com/omacom/omarchy-pkgs/blob/0b48b979291d349982f59e52071f23c7498e9237/pkgbuilds/openai-codex-desktop/PKGBUILD), maintained by [[Person/DHH]], says "Omarchy tracks OpenAI's own Debian repository rather than the AUR, which lags behind releases that ship several times a week." It unpacks OpenAI's `.deb`, replaces `/usr/bin/chatgpt` with a launcher, adds `/usr/bin/codex-desktop`, and also `provides` and `conflicts` with `chatgpt`. On 2026-12-29 it was at `26.1218.102019`, the same version as OpenAI's Arch repository.
				- Its [`.omarchy/package.json`](https://github.com/omacom/omarchy-pkgs/blob/0b48b979291d349982f59e52071f23c7498e9237/pkgbuilds/openai-codex-desktop/.omarchy/package.json) puts it on the `fast` release ring with `auto_merge`, and [`upstream.sh`](https://github.com/omacom/omarchy-pkgs/blob/0b48b979291d349982f59e52071f23c7498e9237/pkgbuilds/openai-codex-desktop/.omarchy/upstream.sh) reads the version and checksums from OpenAI's Debian package index. For coding agents on that ring, [omarchy#19917](https://github.com/omacom/omarchy/pull/19917) says "new upstream releases reach every channel within the hour".
				- The [launcher script](https://github.com/omacom/omarchy-pkgs/blob/0b48b979291d349982f59e52071f23c7498e9237/pkgbuilds/openai-codex-desktop/chatgpt-launcher.sh) passes `--ozone-platform=wayland` in a Wayland session, unless the user picked a platform, and reads extra flags from `~/.config/codex-flags.conf`. OpenAI's own build uses XWayland by default and calls native Wayland "experimental" ([Wayland support](https://learn.chatgpt.com/docs/linux/linux-app#wayland-support)).
				- `omarchy-pkg-add-curated` installs only names listed in `default/omarchy/curated.packages`, which includes `openai-codex-desktop`; at the machine's own session it asks for no password ([omarchy#24513](https://github.com/omacom/omarchy/pull/24513), merged 2026-12-24 after v4.6.3, so a v4.6.3 machine may still ask).
			- **Timeline.**
				- 2026-08-11: OpenAI announces the Linux preview. Its [What's new](https://learn.chatgpt.com/docs/whats-new) entry for August 10–14 names `.deb` for Ubuntu and Debian and `.rpm` for Fedora, and no Arch package.
				- 2026-08-12: [omarchy#6747](https://github.com/omacom/omarchy/pull/6747), by DHH, adds the ChatGPT desktop app under **Install > AI** as `openai-codex-desktop`.
				- 2026-09-08: OpenAI support, in a [community thread asking for Arch support](https://community.openai.com/t/request-for-official-arch-linux-support-for-chatgpt-desktop-app/1390735), says "Arch/CachyOS aren't formally supported yet".
				- Between 2026-09-14 and 2026-09-15: the Linux page adds Arch and `install-arch.sh`. The Wayback Machine's [2026-09-14 copy](https://web.archive.org/web/20260914024432/https://learn.chatgpt.com/docs/linux/linux-app) lists Ubuntu, Debian and Fedora; the [2026-09-15 copy](https://web.archive.org/web/20260915160841/https://learn.chatgpt.com/docs/linux/linux-app) adds Arch.
		- ### The duplicate ChatGPT launcher
			- Omarchy's web app is `~/.local/share/applications/ChatGPT.desktop`, which runs `omarchy-launch-webapp https://chatgpt.com` ([applications/ChatGPT.desktop](https://github.com/omacom/omarchy/blob/9b03269c88f43ac3ed5ff91a51759536b1b02e24/applications/ChatGPT.desktop)). The desktop app's entry is the system file `/usr/share/applications/chatgpt.desktop`. Both are named ChatGPT and use the `chatgpt` icon.
			- [omarchy#6747](https://github.com/omacom/omarchy/pull/6747) dropped the web app because "fresh installs would show two identical-looking ChatGPT entries in the launcher". [omarchy#18909](https://github.com/omacom/omarchy/pull/18909), merged 2026-11-14, brought it back: "anyone who also installs the ChatGPT desktop app sees two entries." The web app is now in every fresh install's launcher list for the global region ([default/regions/global/applications](https://github.com/omacom/omarchy/blob/9b03269c88f43ac3ed5ff91a51759536b1b02e24/default/regions/global/applications)), and **SUPER + SHIFT + A** opens it ([default/hypr/bindings/regions/global.lua](https://github.com/omacom/omarchy/blob/9b03269c88f43ac3ed5ff91a51759536b1b02e24/default/hypr/bindings/regions/global.lua)).
			- A user report, [omarchy#23327](https://github.com/omacom/omarchy/issues/23327) (open), says SUPER + SPACE search ranks the two entries in an order that changes across sessions, "making local Codex projects appear missing" when the web app wins.
			- **To keep only the desktop app:** `omarchy-webapp-remove ChatGPT` deletes the web app's launcher and icon ([bin/omarchy-webapp-remove](https://github.com/omacom/omarchy/blob/9b03269c88f43ac3ed5ff91a51759536b1b02e24/bin/omarchy-webapp-remove)); setting `OMARCHY_REMOVE_NOTIFY=false` skips its notification.
				- `omarchy-refresh-applications` copies every launcher in the region's list back, overwriting ([bin/omarchy-refresh-applications](https://github.com/omacom/omarchy/blob/9b03269c88f43ac3ed5ff91a51759536b1b02e24/bin/omarchy-refresh-applications)). It runs at user provisioning, `omarchy-region-set`, `omarchy-install-preinstalls`, the upgrade to Omarchy 4 and any migration that calls it, and not on every `omarchy update`. A dotfiles step that removes the launcher should therefore run again after updates; a `~/.config/omarchy/hooks/post-update.d/` script is one place for it ([bin/omarchy-hook](https://github.com/omacom/omarchy/blob/9b03269c88f43ac3ed5ff91a51759536b1b02e24/bin/omarchy-hook)). Unsupported: no source shows anyone doing this.
				- To keep SUPER + SHIFT + A from opening the web app, Omarchy's own agent guide says to set `omarchy_preinstalled_bindings = false` in `~/.config/hypr/hyprland.lua`, which drops all preinstalled-app bindings, or to use `hl.unbind(...)` for one ([default/agents/skills/omarchy/hyprland.md](https://github.com/omacom/omarchy/blob/9b03269c88f43ac3ed5ff91a51759536b1b02e24/default/agents/skills/omarchy/hyprland.md)).
				- Hiding the desktop app instead, with a user `chatgpt.desktop` set to `Hidden=true`, confuses Omarchy's agent launcher today: [omarchy#24776](https://github.com/omacom/omarchy/pull/24776) (open) fixes the lookup that ignores the mask.
		- ### What a system upgrade does to the app
			- **With Omarchy's package:** `omarchy update` upgrades it with everything else through `omarchy-update-pacman -Syu` ([bin/omarchy-update-system-pkgs](https://github.com/omacom/omarchy/blob/9b03269c88f43ac3ed5ff91a51759536b1b02e24/bin/omarchy-update-system-pkgs)). Each release re-downloads the whole app; the PKGBUILD's comment puts the compressed package near 322 MB.
			- **With OpenAI's package, two Omarchy behaviours get in the way.** Both are read from Omarchy's source; no report of either happening was found.
				- **Omarchy aborts a direct `pacman -Syu`.** A pre-transaction hook, `00-omarchy-update-guard.hook`, runs `omarchy-update-pacman-guard` on any package upgrade and stops the transaction when pacman was started with `-S` and `-u` outside `omarchy update` ([bin/omarchy-update-pacman-guard](https://github.com/omacom/omarchy/blob/9b03269c88f43ac3ed5ff91a51759536b1b02e24/bin/omarchy-update-pacman-guard), [docs/update-process.md](https://github.com/omacom/omarchy/blob/9b03269c88f43ac3ed5ff91a51759536b1b02e24/docs/update-process.md)). OpenAI's documented update, `sudo pacman -Syu`, is that command, so on Omarchy the update is `omarchy update` instead, which reads every repository in `/etc/pacman.conf`, OpenAI's included. The install script's own `pacman -Syu --needed chatgpt-bin` should hit the same guard whenever any installed package has an update waiting; the guard's message names the bypass, `OMARCHY_ALLOW_DIRECT_PACMAN=1`.
				- **`omarchy-refresh-pacman` rewrites `/etc/pacman.conf`.** It copies Omarchy's template over the file, keeping a `.bak` ([bin/omarchy-refresh-pacman](https://github.com/omacom/omarchy/blob/9b03269c88f43ac3ed5ff91a51759536b1b02e24/bin/omarchy-refresh-pacman)). That removes OpenAI's `Include` line, and the app stops updating without any error. It runs on `omarchy-channel-set`, `omarchy-region-set` and `omarchy-reinstall-pkgs`. Omarchy calls a `pre-refresh-pacman` hook before its upgrade "so custom repositories and IgnorePkg entries shape the downgrade-capable transaction", which is where a dotfiles setup would re-add the line.
			- **Both packages conflict.** Installing one where the other is present makes pacman offer to remove the other.
		- ### Reported problems with the desktop app on Omarchy
			- All are open issues on `openai-codex-desktop`; none mentions OpenAI's `chatgpt-bin`.
				- [omarchy#13873](https://github.com/omacom/omarchy/issues/13873): Codex mode stays on "Starting your task" (`26.924.22138-1`, NVIDIA GPU).
				- [omarchy#17926](https://github.com/omacom/omarchy/issues/17926): the composer is clipped at the bottom of a tiled window.
				- [omarchy#14925](https://github.com/omacom/omarchy/issues/14925): the floating voice overlay blocks clicks beyond what it draws.
				- [omarchy#13682](https://github.com/omacom/omarchy/issues/13682): Omarchy's SUPER + V paste sends Ctrl+V, which the app's embedded terminal reads as `^V`.
				- [omarchy#16033](https://github.com/omacom/omarchy/issues/16033): **Remove > AI > ChatGPT** fails on read-only folders the app creates under `~/.config/Codex`.
			- First-hand use by DHH: his pull requests add, package and wire the app into Omarchy's agent launcher, such as [omarchy#24671](https://github.com/omacom/omarchy/pull/24671), which opens a chosen account's desktop app. No post was found in which he says he uses it day to day.
		- ### What a dot can do on a Linux computer
			- **Computer Use: not on Linux.** "Computer Use is available on macOS and Windows but not yet in the Linux preview. A future release will add Linux support." ([ChatGPT desktop app for Linux](https://learn.chatgpt.com/docs/linux/linux-app)). Where it exists, Computer Use "can't automate terminal apps or ChatGPT itself" ([Computer Use](https://learn.chatgpt.com/docs/computer-use)).
			- **Remote control: not on Linux.** "Remote access supports hosts running the ChatGPT desktop app on macOS and Windows" ([Remote connections](https://learn.chatgpt.com/docs/remote-connections)).
			- **Connecting the computer to a dot: no OS named.** [Connect computers and apps to your dot](https://learn.chatgpt.com/docs/dots/computers-and-apps) says connecting "make[s] its local files, code, and apps available", and the dot "can create local ChatGPT or Codex tasks" there. It lists no operating systems, and the earlier question records that a Linux machine did not show up for the dot.
			- **Local terminal access comes from Codex, not Computer Use.** A local Codex task runs shell commands in the project under Codex's permission profiles, which "are supported on macOS, Linux, WSL, and native Windows" ([Permissions](https://learn.chatgpt.com/docs/permissions)). So on Linux the app's Codex side can run commands in a project folder, while operating other GUI apps is not available. Whether a dot can start such a task on a Linux computer is unsupported by any source.
		- ### Project discovery across platforms
			- The desktop app keys a local project to folders on that computer; its primary folder is where Codex finds `AGENTS.md`, skills and config ([Projects and chats](https://learn.chatgpt.com/docs/projects)). Nothing syncs project lists between machines, so the ghq-based inventory in [[ChatGPT/Dot/Q/How-can-personal-coding-projects-be-declared-once-across-machines]] applies to Linux unchanged.
			- `codex app` opens or installs the desktop app "on macOS or Windows" only ([Developer commands](https://learn.chatgpt.com/docs/developer-commands)); on Linux the app opens with `chatgpt`.
		- ### An install a dotfiles task can repeat
			- Recommended on Omarchy: Omarchy's package, because `omarchy update` keeps it current, it survives `omarchy-refresh-pacman`, and the launcher already prefers native Wayland. Unsupported: this script has not been run.
				- ~~~bash
				  #!/usr/bin/env bash
				  set -euo pipefail
				  # Omarchy: install the ChatGPT desktop app from Omarchy's repository.
				  if command -v omarchy-pkg-add-curated >/dev/null; then
				    if pacman -Qq chatgpt-bin >/dev/null 2>&1; then
				      echo "OpenAI's chatgpt-bin is installed; leaving it in place." >&2
				    else
				      omarchy-pkg-add-curated openai-codex-desktop   # no-op when installed
				    fi
				    # Keep one ChatGPT entry in the launcher.
				    if [[ -f ~/.local/share/applications/ChatGPT.desktop ]]; then
				      OMARCHY_REMOVE_NOTIFY=false omarchy-webapp-remove ChatGPT
				    fi
				  # Plain Arch: OpenAI's script, once.
				  elif command -v pacman >/dev/null \
				     && ! pacman -Qq chatgpt-bin >/dev/null 2>&1 \
				     && ! pacman -Qq openai-codex-desktop >/dev/null 2>&1; then
				    dir=$(mktemp -d)
				    curl --proto '=https' --tlsv1.2 -fL -o "$dir/install-arch.sh" \
				      https://persistent.oaistatic.com/codex-app-prod/linux/install-arch.sh
				    sudo bash "$dir/install-arch.sh"
				  fi
				  ~~~
			- `omarchy-pkg-add-curated` returns at once when the package is present, and is marked `omarchy:hidden=true`, so Omarchy may rename it; `omarchy install ai chatgpt` is the public command, but it also opens the app. `pacman -Q` matches package names, not the `chatgpt` name both packages provide, so the checks name each package.
			- The same task should verify: `command -v chatgpt`, `pacman -Qi openai-codex-desktop` (or `chatgpt-bin`), and that `~/.local/share/applications/ChatGPT.desktop` is gone.
		- ### Research steps
			- Fetched OpenAI's Linux page, What's new, Computer Use, dots, remote connections, permissions, projects and developer-commands docs as Markdown; read `install-arch.sh` and the Arch repository's index and file list without running anything.
			- Dated Arch support from the Wayback Machine's 42 copies of the Linux page.
			- Read Omarchy's source at `9b03269` through the GitHub API (no local clone): the install and remove scripts, launcher list, key bindings, pacman guard, `omarchy-refresh-pacman`, `omarchy-refresh-applications`, hooks, docs, and the pull requests that added and changed the app.
			- Read the `openai-codex-desktop` PKGBUILD in omacom/omarchy-pkgs.
			- Searched omacom/omarchy issues and pull requests, the AUR and the OpenAI community forum for reports.
			- Ran one [[ChatGPT/Deep-Research]] report on the same question; it finished in 17 minutes with 0 searches and 0 citations, so nothing from it is used here.
