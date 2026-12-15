logseq-entity:: [[Logseq/Entity/Definition]]

- # Package Manager
	- In this garden, **Package Manager** pages model a tool that installs, upgrades and removes software packages from one or more [[Package/Repository]] sources, such as [[pacman]], [[apt]], [[snap]] or [[Brew]].
	- ## Examples in this garden
		- [[pacman]], [[apt]], [[snap]] — operating-system package managers.
		- [[Brew]], [[aqua]] — package managers that sit beside the operating system's own; [[aqua]] is also a [[Package/Manager/Meta]].
	- ## What counts as a Package Manager
		- A tool whose job is to fetch packages from a repository and keep them installed: system package managers, language package managers such as [[uv]] or [[cargo]], and meta package managers that draw on several ecosystems.
		- Not a Package Manager: a [[Package/Repository]] itself (the Arch `extra` repository, the Snap Store), a single package, or a [[Logseq/Entity/Software/Distribution]] that ships one.
	- ## Combined with Software Project
		- A package manager is a piece of software, so each instance also declares [[Logseq/Entity/Software/Project]], Software Project first: `logseq-entity:: [[Logseq/Entity/Software/Project]], [[Logseq/Entity/Package/Manager]]`. Naming, the H1 link and the repository line follow that definition.
		- A meta package manager keeps its `tags:: [[Package/Manager/Meta]]`.
	- ## What a Package Manager page records
		- **Platform** — the operating systems or language ecosystem it serves, and the [[Linux/Distro]] or other platform it is native to.
		- **Package format** — what a package is on disk, such as a `.deb` or `.pkg.tar.zst` file, a snap, or a bottle.
		- **Repositories** — where packages come from and where that list is configured.
		- **Declaration** — whether a file can declare the packages a machine should have, as a [[brew/file]] does for [[Brew]], or whether the installed set exists only as the machine's state. This decides how [[My/Dotfiles]] can declare software for that platform.
	- ## Finding and deduplicating
		- Search the command name, the project's own name (`APT`, `Snap`, `Homebrew`) and aliases, and pages tagged [[Package/Manager/Meta]].
