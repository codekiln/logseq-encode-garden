see-also:: [[My/Dotfiles/Q/How-should-my-dotfiles-declare-dependencies-for-each-platform]], [[My/AI/Rule/Build-Dotfiles-Behaviors-for-Every-Platform]], [[My/Dotfiles/Process/Adding a New Global Dependency/Idea]]

- # What kept going wrong
	- My agents add a dependency only for the operating system they're working on. One adds a cask to the [[brew/file]] on my Mac, another adds a package to `omarchy.packages` on my [[Omarchy]] desktop, and the other platforms get nothing and no reason. Comments in those files sometimes say which line covers the same app elsewhere, but nothing checks them. When an agent first built the catalog below, it found the Brewfile's `cask "conductor"` with no word about Omarchy or WSL, and Claude Desktop and Cursor installed on my Mac with nothing installing them on Omarchy.
	- I want each expectation declared once, with every platform my dotfiles support either providing it or saying why not. [codekiln/dotfiles#1275 · define portable desired-state profiles and platform adapters](https://github.com/codekiln/dotfiles/issues/1275) asked for this.
- # What I decided
	- My dotfiles keep installing software the way they do now: the Brewfile and `Brewfile.privileged` on macOS and WSL, `omarchy.packages` and `omarchy-aur.packages` on Omarchy, and the [[mise]] config everywhere. A new chezmoi data file, `chezmoi/.chezmoidata/dependencies.toml`, names each logical dependency and, for every platform in `platforms.toml`, the entry that installs it there or why none does.
	- `scripts/deps check` runs in the pre-commit hook. It fails a dependency that leaves a platform unanswered, and it fails an entry in a Brewfile or an Omarchy package list that no dependency names. That reverse check is the one that catches an agent adding a cask for its own platform only.
	- No new tool. [[Nix/home-manager]], [[Ansible]] and [[Microsoft/DSC]] each solve part of this; none of them reads the lists my dotfiles already have, and each would add a third way of installing software beside [[Brew]] and [[pacman]].
	- [codekiln/dotfiles#1278 · declare each dependency once, with an answer for every platform](https://github.com/codekiln/dotfiles/pull/1278) built the catalog, the check and `scripts/deps plan`, `verify` and `apply`.
- # What I compared
	- | Source | What it does well | Why I didn't adopt it whole |
	  | --- | --- | --- |
	  | [[chezmoi]] data and `modify_` templates | `.chezmoidata` files merge into one dictionary every template reads ([.chezmoidata](https://www.chezmoi.io/reference/special-directories/chezmoidata/)). A `modify_` template reads the current file on stdin and prints the new one, so `setValueAtPath` can set one JSON key and keep the rest ([manage different types of file](https://www.chezmoi.io/user-guide/manage-different-types-of-file/)). | I did adopt it: the catalog is chezmoi data. `modify_`, with `setValueAtPath` or `patchJsonc` ([[chezmoi/Modify-Script]]), is a candidate for a settings adapter, but it rewrites the whole file on every apply and has no check for a concurrent write by the app. |
	  | [[Nix/home-manager]] | Typed options with defaults, merged across modules, with override priorities, so a shared default and a machine override are both declared ([manual](https://nix-community.github.io/home-manager/)). | My dotfiles retired Nix in 2026. A managed file becomes a read-only link into the Nix store by default, which breaks an app that writes its own settings file. |
	  | [[json/Merge-Patch]] (RFC 7396) | A patch shaped like the target, applied twice with the same result. | `null` deletes, so it can't set a null, and arrays are replaced whole, which would drop an extension the app added. |
	  | [[json/Patch]] (RFC 6902) | Operations on JSON Pointer paths, with `test` to assert a value and all-or-nothing application. | `add` on an array inserts again each run, so a patch isn't idempotent. `test` is the right shape for verify. |
	  | [[Microsoft/DSC]] v3 | Resources are command-line programs with get, test and set, and what-if reports a set without making it ([resources overview](https://learn.microsoft.com/en-us/powershell/dsc/concepts/resources/overview?view=dsc-3.0)). Runs on macOS, Linux and Windows. | Ships `apt` and `brew` resources but no pacman one, and its documents have no platform key; a platform needs an assertion resource and `dependsOn`. I took its get, test and set contract as plan, verify and apply. |
	  | [[Ansible]] | Check and diff modes; variables layered from all hosts to a group to one host to extra vars ([variable precedence](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_variables.html)). | `ansible.builtin.package` passes the name through unchanged, so per-OS names are still mine to keep ([package module](https://docs.ansible.com/ansible/latest/collections/ansible/builtin/package_module.html)), and it brings Python, ansible-core and a collection for brew and pacman. |
	- What my dotfiles already had: [[rulesync]] merges declared keys into `~/.claude/settings.json` and leaves the rest, which is how the settings section below already works for one file; `machine.toml` profiles turn software on per machine; `test/wsl-macos-parity.sh` fails when one platform gets a file another doesn't, less a stated list; and the Chrome extension list in `chrome-extensions.toml` is one list every machine with Chrome reads.
- # The catalog
	- One table per logical dependency, keyed by what it is, such as `nerd-font` or `claude-desktop`, with a `description` and the garden page it links.
	- Each platform id from `platforms.toml` (`darwin`, `omarchy`, `wsl`, `codespace`, `linux`) holds one answer:
		- `provider` and `name`: the entry that installs it there. Kinds: `brew` and `cask` (either Brewfile), `winget` (a Windows package, written as a `winget` line in either Brewfile, which `brew bundle` installs through `winget.exe` on WSL), `pacman` (`omarchy.packages`), `aur` (`omarchy-aur.packages`), `omarchy` (Omarchy's own lists), `mise` (the global mise config), `system` (the OS ships it) and `task` (a mise task installs it). `system` and `task` also carry a `reason`.
		- `unsupported`: why the dependency doesn't apply there. A reason several dependencies share is declared once. A Codespace and other Linux machines take only my editor and terminal configs and my mise tools, never desktop apps, so every desktop app answers them with the same reason, declared once under `[reasons]` and named as `@overlay-only`.
		- `missing`: the issue that tracks a platform still waiting for it, such as [codekiln/dotfiles#1276 · Install Claude Desktop and Cursor on Omarchy, or record why not](https://github.com/codekiln/dotfiles/issues/1276).
	- Example:
		- ~~~toml
		  [dependencies.wezterm]
		  description = "WezTerm, the terminal on Windows, configured close to Ghostty"
		  garden = "WezTerm"
		  darwin = { provider = "cask", name = "wezterm" }
		  wsl = { provider = "winget", name = "wez.wezterm" }
		  omarchy = { unsupported = "Omarchy runs Ghostty, the Mac's terminal; WezTerm is kept for Windows, where Ghostty has no build" }
		  codespace = { unsupported = "@overlay-only" }
		  linux = { unsupported = "@overlay-only" }
		  ~~~
	- ## Which answer wins
		- A dependency's `default` table answers every platform without a table of its own, and a platform's table wins over it. `github-cli` comes from mise everywhere, and from pacman on Omarchy, because git's credential helper there needs `/usr/bin/gh`.
		- A dependency with `profile = "<name>"` applies only on a machine whose `machine.toml` turns that profile on.
		- A machine can skip a dependency with a reason, under `[dependencies.skip]` in its own `machine.toml`. That wins over everything above.
	- ## Both directions
		- Forward: every dependency answers every platform, and each entry it names is in its list, with an `if OS.<os>?` guard that lets that platform read it.
		- Reverse: every brew, cask and winget line in either Brewfile and every line of the Omarchy lists is named by one dependency, and no more. `scripts/deps which cask:wezterm` prints the dependency behind an entry.
		- mise tools are checked forward only. The global mise config is the shared default for every platform, so a tool joins the catalog when one platform departs from it.
- # The adapter contract
	- Every provider answers the same three commands, reported by dependency.
		- **plan** asks the provider whether each entry is installed (`brew list`, `winget.exe list`, `pacman -Q`, `mise where`) and changes nothing. Each dependency gets one line: `ok`; `install` when it's missing; `unsupported` with its reason; `gap` with its issue; `unchecked` when the provider can't be asked, such as a Mac's casks planned from my Omarchy desktop; `off` when its profile is off on this machine; or `skipped` when this machine's `machine.toml` skips it.
		- **verify** is plan with an exit code: 1 when any dependency needs an install or has a gap.
		- **apply** installs what installs unattended, a `chezmoi/Brewfile` entry or a mise tool, and for anything that needs sudo prints the privileged task that installs it, such as `mise run omarchy:privileged`. It ends with verify. A run with nothing to do writes nothing.
	- Tests run plan, verify and apply on every platform with fake `brew`, `winget.exe`, `pacman` and `mise` commands that install nothing.
- # Settings an app writes itself
	- Some files my dotfiles want a say in are written by the app too: `~/.claude/settings.json`, Codex's `config.toml`, Cursor's settings, a browser's preferences. A settings adapter, a small program per app, sets the keys I chose and leaves the rest of the file as the app wrote it.
	- It declares each key by its JSON Pointer path and value. Objects merge key by key, as [[json/Merge-Patch]] does, and a key the declaration doesn't name is never removed.
	- Deletion is its own list of paths. `null` is a value an app can mean, so it never deletes.
	- An array is either replaced whole, when the declaration says so, or has the declared members added and every other member kept in its order, so an app's own additions survive.
	- verify checks each path the way a [[json/Patch]] `test` does, and plan prints each path that would change.
	- apply reads the file, computes the result, and writes nothing when nothing changes. Otherwise it writes a temporary file beside the original, checks that the original hasn't changed since it was read, and renames the temporary file over it. If the app wrote in between, apply stops and says so, and the next run starts again.
	- When a declared path's parent isn't an object, or the value there has another type than the declared one, the app's schema has moved. The adapter reports a conflict for that path and writes nothing.
	- Never touched: tokens and other credentials; permissions and trust settings, which stay per machine and which I approve in the app's own prompt on that machine; and a browser's `Secure Preferences` or any file its own signature protects. A browser setting goes through the browser's supported route, such as its managed policy files.
	- Today [[rulesync]]'s key merge into `~/.claude/settings.json` follows this contract (`openspec/specs/claude-code-settings-expectations` in my dotfiles). The next app-owned file my dotfiles take on, likely Codex's `~/.codex/config.toml`, gets the first adapter of its own.
- # What comes next
	- [codekiln/dotfiles#1277 · tend-dotfiles reports scripts/deps verify by dependency](https://github.com/codekiln/dotfiles/issues/1277) puts verify's report into each tend run.
	- Once a month of tend runs passes with no entry added outside the catalog, a chezmoi template could write the provider lists from it, and the names would live in one place.
