logseq-entity:: [[Logseq/Entity/Software/Project]], [[Logseq/Entity/Package/Manager]]

- # [Snap](https://snapcraft.io/)
	- Canonical's package manager for self-contained Linux applications, run by the `snapd` daemon. Native to [[Linux/Distro/Ubuntu]]; available on other distributions, Arch included, by installing `snapd`.
	- **Package format** — a snap: a compressed, read-only image that bundles the application with its dependencies and runs sandboxed.
	- **Repositories** — the Snap Store, run by Canonical, is the one repository ([[Package/Repository]]).
	- **Declaration** — none built in. Snaps update themselves in the background.
	- Compared with [[apt]]: [[snap/Q/How-is-snap-different-from-apt]]
	- Not part of [[Omarchy]]; Omarchy's [[pacman]] repositories carry its desktop apps instead.
