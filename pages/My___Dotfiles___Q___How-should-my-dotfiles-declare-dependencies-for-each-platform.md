logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[My/Dotfiles/Process/Adding a New Global Dependency/Idea]], [[My/Dotfiles/Dependency-Catalog]]

- # Given my principles, how should [[My/Dotfiles]] declare dependencies once, with a translation for each platform?
	- Asked [[2026-12-14 Mon]] in [[Omarchy/Log/26/12/14-Mon]], after finding that the Brewfile cannot declare Spotify on [[Omarchy]] ([[Omarchy/Q/Why-cant-my-Brewfile-declare-packages-on-Omarchy]]). Read from the dotfiles at `main` on that day.
	- ## [[AI Answer]]
		- **Short answer:** keep the layers the dotfiles already have and add one for Omarchy, without writing a translator. [[mise]] stays the single declaration for everything that runs on both platforms. Each platform then gets one manifest in its own standard format for what mise cannot install: the [[brew/file]] on macOS, and on Omarchy a `.packages` file of [[pacman]] names, the format Omarchy uses for its own install lists. A check that every Brewfile entry has an Omarchy counterpart or a written reason for having none stands in for the translator.
		- **What the dotfiles already do**
			- `~/.config/mise/config.toml` declares the command-line tools and runtimes, and chezmoi applies the same file on macOS and Omarchy. Most of the cross-platform work is done: the Brewfile holds one formula.
			- [[My/Dotfiles/openspec/specs/brewfile-style]] already says only what mise cannot do belongs in the Brewfile, and a script removes brew installs the Brewfile does not declare.
			- What is left is platform-specific by nature: the casks (Claude, Logseq, Docker Desktop, Ghostty, Obsidian, WezTerm, Git Credential Manager, Grok, a Nerd Font).
		- **The proposed layout**
			- 1. **mise, shared** — no change. A tool moves here whenever mise can install it on both platforms, so the per-platform lists shrink over time ([[My/Principle/Follow Ratchet Migrations]]).
			- 2. **macOS: the Brewfile** — no change.
			- 3. **Omarchy: `omarchy.packages`** — one pacman name per line, installed by a chezmoi `run_onchange_` script with `sudo pacman -S --needed - < omarchy.packages`, which runs again whenever the list changes. Packages Omarchy already installs stay out of it.
			- 4. **Omarchy: web apps** — a short list of name, URL and icon that the same script passes to `omarchy-webapp-install`, for services whose app is the website ([[Omarchy/Web-App]]).
			- AUR packages, such as Logseq's, go on a separate list installed with `yay`, as `Brewfile.privileged` splits casks that need an administrator.
		- **The translation, written down rather than generated**
			- Each Omarchy entry carries a comment naming the Brewfile line it covers. Each Brewfile entry with no Omarchy counterpart is named with a reason: macOS-only, Omarchy ships it, or a web app on Omarchy.
			- A test fails when a Brewfile entry has neither. Adding a cask then forces a decision about Omarchy instead of leaving a silent gap ([[My/Principle/Make Illegal States Unrepresentable]], [[My/Principle/Explicit is better than Implicit]]). The `.chezmoiignore` Omarchy section already works this way: every excluded file carries its reason.
			- From pacman today: `obsidian`, `docker`, `wezterm` and `ttf-jetbrains-mono-nerd` are in Arch's `extra`; `ghostty`, `claude-desktop` and `spotify` are in Omarchy's repository; Logseq is only in the AUR; Docker Desktop and Git Credential Manager have no package ([[Omarchy/Q/Which-git-credential-helper-should-my-dotfiles-use-on-Omarchy]]).
		- **Keeping the list complete** — the Omarchy counterpart of the weekly Brewfile comparison lists `pacman -Qqe`, minus Omarchy's own lists in `/usr/share/omarchy/install/*.packages`, minus `omarchy.packages`. Whatever remains was installed by hand and is either declared or removed.
		- **Why not one manifest with a name for each platform**
			- A single file with entries like `logseq: {brew: …, pacman: …}` would need a custom script to read it on each platform. That is new surface area to maintain in place of two standard formats each platform's own tools already read ([[My/Principle/Simplify/Prefer Standards and Defaults]], [[My/Principle/Simplify/Minimize Surface Area]]).
			- The names rarely translate one for one: a cask on macOS can be a web app, an AUR package or nothing at all on Omarchy. A mapping file would still need the per-entry reasons that the comments hold.
			- [[Nix]] with [[Nix/home-manager]] is the fully declarative option across platforms, and the dotfiles retired it in 2026 for mise and brew. Reopening it for GUI apps would bring back a third package manager.
		- **Later** — [[My/Dotfiles/Dependency-Catalog]] (2026-12-31) keeps this layout and adds the check as a catalog: one table per dependency answering every platform, checked against the Brewfiles and the Omarchy lists in both directions.
		- **Next** — this answers open question 3 of [[Omarchy/Q/How-should-my-dotfiles-fit-Omarchy]] and would be a dotfiles [[OpenSpec]] change.
