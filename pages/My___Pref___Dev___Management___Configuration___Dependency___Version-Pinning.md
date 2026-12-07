see-also:: [[My/Principle/Simplify/Prefer Standards and Defaults]], [[My/Pref/Dev/Management/Configuration/Dependency/Comment Style]], [[Lockfile]]

- # Version Pinning
	- ## Default to the newest release
		- Declare a dependency at `latest`, or at the tool's own moving channel such as `lts` for [[NodeJS]], unless a specific reason to hold it back has been found and written down.
		- The update process keeps an unpinned dependency current. A pinned one stays where it was put until someone moves it by hand.
	- ## A pin needs a written reason
		- The reason goes in a comment directly above the entry, in the style of [[My/Pref/Dev/Management/Configuration/Dependency/Comment Style]]. The comment says *pinned*, says what breaks on a newer version, and names what would let the pin go, such as an upstream release that fixes the problem.
		- A pin with no comment is a mistake to fix, not a decision to respect: unpin it, or find the reason and write it down.
	- ## Pin as coarsely as the reason allows
		- When a pin has to stay, hold back the major version, or the minor version, not the patch: `python = "3.14"`, `node = "24"`, `fnox = "1"`. A coarse pin still takes fixes and security releases.
		- A coarse pin also lets one install serve several projects. When my global [[mise]] config and a project both write the same version string, mise resolves both to one installed copy instead of installing a second one.
		- An exact version (`0.1.18`) is for a known-bad release range, such as a release that lost its supply-chain attestation, and its comment names the release that would end it.
	- ## Locks are not pins
		- A [[Lockfile]], such as `mise.lock`, `package-lock.json`, `lazy-lock.json` or an action pinned to a commit SHA, records what a resolver picked. It is fine to commit one, as long as an update process refreshes it.
		- A lock that nothing refreshes stalls the same way a pin does, so each lock should have a task that moves it forward.
	- ## Cases
		- [[TWG]] sat at 1.3.3 under mise's http backend and missed upgrades.
		- [[Playwright/CLI]] was pinned at `0.1.18` in my dotfiles, with a good reason: `0.1.19` shipped without npm provenance. Every release from `0.1.20` on carried provenance again, and the pin held the tool back from September to December 2026, because nothing rechecked the condition the comment named.
