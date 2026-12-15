logseq-entity:: [[Logseq/Entity/Term]]

- # Package Repository
	- A server that publishes packages, with a signed index of them, for a [[Package Manager]] to download. A machine lists the repositories it trusts in its package manager's configuration, and the package manager searches them in that order.
	- Examples: Arch's `core`, `extra` and `multilib` for [[pacman]]; Debian and Ubuntu archives for [[apt]]; the Snap Store for [[snap]]; Omarchy's own `omarchy` repository, explained in [[Omarchy/Q/How-does-Omarchy-install-software-if-it-is-just-Arch]].
	- A [[Logseq/Entity/Software/Distribution]] can add a repository of its own on top of its base platform's, for packages the base doesn't carry or that it builds itself.
