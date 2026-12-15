logseq-entity:: [[Logseq/Entity/Software/Project]], [[Logseq/Entity/Package/Manager]]

- # [pacman](https://pacman.archlinux.page/)
	- The package manager of [[Linux/Distro/Arch]], and so of [[Omarchy]].
	- Written in [[C]].
	- **Package format** — `.pkg.tar.zst` archives, built from `PKGBUILD` scripts.
	- **Repositories** — listed as `[name]` sections in `/etc/pacman.conf`, searched top to bottom: Arch's `core`, `extra` and `multilib`, plus any a distribution adds, such as Omarchy's `omarchy` ([[Package/Repository]]).
	- **Declaration** — none built in: the installed set is the machine's state. `pacman -S --needed <packages>` installs what's missing from a list, so a dotfiles repository can keep that list itself.
	- `pacman -Syu` upgrades the whole system; Arch doesn't support upgrading one package without the rest.
	- The Arch User Repository (AUR) holds community `PKGBUILD`s that pacman doesn't fetch itself; a helper such as `yay` builds and installs them.
