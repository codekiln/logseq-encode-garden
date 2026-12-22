logseq-entity:: [[Logseq/Entity/Decision]]
status:: open
datetime-last-updated-by-ai:: 2026-12-22 09:10 EST
asked-by:: `ghi-597-snowflake-cli-resolvable`, for `dot-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Accept-the-Repacked-cargo-quickinstall-Asset")`
date:: [[2026-12-19 Sat]]

- # Should mise accept the repacked [[eza]] 0.23.5 tarball that [[cargo-quickinstall]] republished with a new checksum?
	- ## Situation
		- `~/.config/mise/mise.lock` pins `eza-0.23.5-aarch64-apple-darwin.tar.gz` from cargo-quickinstall at `sha256:c351f9506f6e30a8efb61701afc2313986004b8813c466c0f8b947db1ae891e9`.
		- eza is not installed right now. On 2026-12-18 a `mise install --force` by this worker removed it, and the reinstall failed: "Checksum mismatch".
	- ## Complication
		- The asset GitHub serves now hashes to `sha256:15860aa0daa8f7271ca418a545f0d9f00aed234ec2568cd1e925b46eabdc126d`, and GitHub's own asset digest agrees. It was replaced at 2026-12-14T01:41:10Z. The release itself dates from 2026-07-18.
		- While eza is missing, any mise run that auto-installs yazi deadlocks: yazi's postinstall runs `mise run yazi:plugins`, which tries to install eza while its parent mise holds the lock. That has stopped three commit hooks. [codekiln/dotfiles#597](https://github.com/codekiln/dotfiles/issues/597) removes that nested run, but until eza is back, yazi stays uninstalled too.
		- I could not verify the minisign `.sig`. No minisign tool is installed, and cargo-quickinstall's README gives no public key.
		- The old tarball is gone. It is not in mise's cache or downloads folder, and the Wayback Machine is offline, so the old and new binaries cannot be compared byte for byte.
		- `ghi-597-snowflake-cli-resolvable`, a Claude Code worker under `dot-manager`, asks. Auto mode blocked it from changing the checksum in `~/.config/mise/mise.lock`, because that means trusting a binary that differs from the one I locked.
		- A checksum mismatch can be a supply-chain attack. Only I can accept that risk for my machine.
	- ## Question
		- Accept the new checksum, build eza from source, or leave eza out until the signature is checked?
	- ## Answer
		- Accept. The change is explained by an upstream repack, not a new build:
			- cargo-quickinstall merged [#763 "Delete unused V7 packages and repack the rest as ustar"](https://github.com/cargo-bins/cargo-quickinstall/commit/0c25565f) on 2026-12-11 and [#767 "Chain the V7 repack runs"](https://github.com/cargo-bins/cargo-quickinstall/commit/fe0221f5) the same day. Every eza 0.23.5 asset, for all twelve targets, was re-uploaded between 2026-12-14 and 2026-12-15, which fits a scheduled repack.
			- The `eza` file inside the new tarball keeps its build timestamp, 2026-07-20 04:12, two days after the release. A repack changes the tar header and gzip bytes, not the binary.
			- Read without running it, the binary is a 2,000,960-byte arm64 Mach-O, ad hoc linker-signed. It links only system libraries (libiconv, Security, CoreFoundation, libz, libSystem), and its embedded paths are eza-0.23.5 crate sources built on a GitHub Actions runner.
	- ## Options
		- Accept the repacked tarball. **Recommended.** Reply `accept`.
			- Run the command already typed into the pane under the worker's pane: it changes the one checksum line, installs eza alone with auto-install off, and prints where it landed. Then yazi can be installed.
			- Risk: I trust cargo-quickinstall's account and CI without a signature check. If an attacker controlled them, the repack would be good cover.
		- Build eza from source with cargo. Reply `build`.
			- Change the entry to `"cargo:eza" = "latest"`, as `cargo:resvg` is on Linux. It builds from crates.io source, with no third-party binary.
			- Needs the Rust toolchain, which the forced reinstall also left without an active default. Each upgrade takes a few minutes to compile. It is a change to my dotfiles, made through a pull request.
		- Leave eza out until the signature is checked. Reply `wait`.
			- Install minisign, find cargo-quickinstall's key in its source, and verify the `.sig` before accepting.
			- Takes longer, and yazi stays uninstalled meanwhile. Hooks that start mise still risk the deadlock until #597's fix is applied on this machine.
	- ## Evidence
		- Release and asset times: `gh api repos/cargo-bins/cargo-quickinstall/releases/tags/eza-0.23.5`.
		- The lock entry: `~/.config/mise/mise.lock`, `[tools.eza."platforms.macos-arm64"]`.
		- Static checks on the new tarball: `tar -tvzf` (one file, `eza`, dated Jul 20 04:12), `file`, `otool -L`, `codesign -dv` and `strings`. The binary was not run.
		- How the outage started and how the deadlock works: [codekiln/dotfiles#597](https://github.com/codekiln/dotfiles/issues/597).
	- ## My Decision
		-
