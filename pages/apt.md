logseq-entity:: [[Logseq/Entity/Software/Project]], [[Logseq/Entity/Package/Manager]]

- # [APT](https://wiki.debian.org/Apt)
	- The Advanced Package Tool: the package manager of [[Linux/Distro/Debian]] and the distributions built on it, such as [[Linux/Distro/Ubuntu]].
	- **Package format** — `.deb` archives, installed underneath by `dpkg`.
	- **Repositories** — listed in `/etc/apt/sources.list` and `/etc/apt/sources.list.d/`. A vendor adds its own by dropping a file there with its signing key, as Spotify's Linux download page asks for `spotify-client` ([[Package/Repository]]).
	- **Declaration** — none built in; `apt install <packages>` from a list is the usual way to declare one.
	- Not used on Arch or [[Omarchy]], where [[pacman]] fills this role.
