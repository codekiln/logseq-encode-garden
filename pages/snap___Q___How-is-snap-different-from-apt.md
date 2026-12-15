logseq-entity:: [[Logseq/Entity/Question]]

- # How is [[snap]] different from [[apt]]?
	- Asked [[2026-12-14 Mon]] while reading about Spotify's Linux download page, which offers only a snap and an apt repository ([[Omarchy/Q/Does-Spotify-Lossless-need-anything-beyond-what-Omarchy-ships]]).
	- ## [[AI Answer]]
		- **Short answer:** they differ in who packages the software and where its libraries live. apt installs a distribution's own packages into the shared system; a snap is one self-contained image per app, built by the vendor and run from Canonical's store on any distribution.
		- **apt**
			- Installs `.deb` packages that [[Linux/Distro/Debian]] or [[Linux/Distro/Ubuntu]] build and test for that release.
			- Packages share the system's libraries, so a library fix reaches every program at once, and everything updates together with `apt upgrade`.
			- Works only on Debian and the distributions built on it. A vendor that wants in, such as Spotify, runs its own apt repository for each.
		- **snap**
			- A compressed, read-only image that carries the app's own libraries, mounted at run time and confined by a sandbox.
			- Updates itself in the background, from the one Snap Store that Canonical runs.
			- Runs on any distribution with the `snapd` daemon, so a vendor publishes one build for all of them. The cost is larger downloads, a copy of each library per app, and slower first launches.
		- **On Ubuntu they overlap** — both are installed, and some apt packages, Firefox among them, only install the snap.
		- **On [[Omarchy]] neither applies** — [[pacman]] installs Arch's packages and Omarchy's own repository ([[Omarchy/Q/How-does-Omarchy-install-software-if-it-is-just-Arch]]).
