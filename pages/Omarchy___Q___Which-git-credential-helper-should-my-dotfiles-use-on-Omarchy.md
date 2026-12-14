logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[GitHub/CLI/Q/Where-should-gh-store-its-token-on-WSL]], [[mise/Shim]]

- # Which git credential helper should my [[My/Dotfiles]] use on [[Omarchy]]?
	- Asked [[2026-12-13 Sun]] while setting up my first Omarchy machine, part of [[Omarchy/Q/How-should-my-dotfiles-fit-Omarchy]]. The decision is recorded in the OpenSpec change [omarchy-workstation-profile](https://github.com/codekiln/dotfiles/tree/main/openspec/changes/omarchy-workstation-profile).
	- Omarchy facts on this page were observed on [[Omarchy/v/4/6/1]] (pacman package `omarchy 4.6.1-1`). Check them against the installed version after an upgrade.
	- ## [[AI Answer]]
		- **Short answer:** have git ask `/usr/bin/gh`, from Arch's `github-cli` package, when it is installed, and fall back to mise's `gh` otherwise. Then git can authenticate to GitHub in any directory, whether or not that directory's `mise.toml` is trusted.
		- **Why the macOS helper breaks**
			- On macOS my `~/.gitconfig` sets `gh auth git-credential` as the helper for `https://github.com` and `https://gist.github.com`, and `gh` runs through a [[mise/Shim]].
			- A mise shim resolves its tool from the mise config of the current directory. Inside a repository whose `mise.toml` is not trusted, the shim fails, so the helper fails, and `git fetch` and `git push` cannot authenticate until someone runs `mise trust`. It happened inside the dotfiles repository on the first Omarchy machine, and any cloned repository that carries a `mise.toml` fails the same way.
			- git runs the helper on every fetch and push, so the helper should not depend on the directory git runs in.
		- **What Omarchy 4.6.1 has to work with**
			- GNOME Keyring runs, so `gh auth login --web` stores its token in the keyring.
			- git 2.56.1 ships `/usr/lib/git-core/git-credential-libsecret`.
			- Arch's `extra` repository has `github-cli` 2.106.0, which installs `/usr/bin/gh`.
			- [[Git/Credential Manager]] is not in Arch's official repositories.
			- mise itself is the pacman package `mise-bin` at `/usr/bin/mise`.
		- **The four options**
			- 1. **Chosen: `/usr/bin/gh` from pacman, falling back to mise's `gh`**
				- The system `gh` needs no mise and uses the same keyring login as mise's `gh`. Omarchy's system updates keep it current, the same way they keep mise current.
				- The fallback keeps a new machine working before anyone runs `sudo pacman -S github-cli`.
				- The rendered helper in `~/.gitconfig`:
					- ~~~
					  [credential "https://github.com"]
					  	helper =
					  	helper = "!f() { if [ -x /usr/bin/gh ]; then exec /usr/bin/gh auth git-credential \"$@\"; fi; exec gh auth git-credential \"$@\"; }; f"
					  ~~~
				- The same two lines are written for `https://gist.github.com`. The empty `helper =` clears any helper set earlier, so git asks only `gh` for GitHub.
			- 2. **`git-credential-libsecret`**
				- Git would need no `gh` at all and would store the credential in GNOME Keyring.
				- The token would be copied in once from `gh auth token`, giving a second copy that a new `gh auth login` or a revoked token does not update.
			- 3. **Git Credential Manager**, as macOS uses for hosts other than GitHub
				- Not in Arch's official repositories, so it would have to come from outside them, such as the AUR, and it brings a .NET runtime with it.
			- 4. **Keep the mise shim and trust my repositories with mise's `trusted_config_paths` setting**
				- Removes the failure in my own repositories, but a repository cloned from someone else still fails until it is trusted.
