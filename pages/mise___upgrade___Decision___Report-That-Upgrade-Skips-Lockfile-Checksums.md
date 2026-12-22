logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: decided
asked-by:: `mise-upstream-report-decision` in [[Claude Code]], for `dot-manager`
date:: [[2026-12-21 Mon]]
decided:: [[2026-12-22 Tue]]
see-also:: [[mise/upgrade]], [[mise/Lockfile]], [[mise/Backend/vfox]], [[mise/Backend/http]], [[eza/Decision/Accept-the-Repacked-cargo-quickinstall-Asset]]

- # Should we tell jdx/mise that `mise upgrade` installs downloads that don't match mise.lock, and how?
- ## Why it's mine
	- `mise-upstream-report-decision`, a Claude Code worker under `dot-manager`, asks. It will post or send the report in its own pane once you choose.
	- Any report goes out under your GitHub account or your email, to a project you don't own. An outward action in your name is yours to approve.
- ## Situation
	- [codekiln/dotfiles#899 · every install checks mise.lock's checksum](https://github.com/codekiln/dotfiles/pull/899), for [codekiln/dotfiles#792 · tool:upgrade installs a vfox tool whose download no longer matches mise.lock](https://github.com/codekiln/dotfiles/issues/792), found that [[mise/upgrade]] never checks a download against [[mise/Lockfile]]'s checksum. `mise install` refuses the same download.
	- It was found in real use: on 2026-12-18 [[cargo-quickinstall]] republished [[eza]] 0.23.5 with a new checksum. `mise install` refused it ([[eza/Decision/Accept-the-Repacked-cargo-quickinstall-Asset]]); our `tool:upgrade`, then built on `mise upgrade`, installed it without a word.
	- Reproduced on [[mise/Backend/vfox]] and [[mise/Backend/http]] with mise 2026.12.14.
	- Your machine is already safe: #899 merged, so `tool:upgrade` and `lsg:update` no longer use `mise upgrade`. A report only helps upstream and other users.
	- The worker drafted a report: [docs/upstream/mise-upgrade-skips-lockfile-checksums.md at aee7704a](https://github.com/codekiln/dotfiles/blob/aee7704a/docs/upstream/mise-upgrade-skips-lockfile-checksums.md).
	- Search of jdx/mise on 2026-12-21, issues and discussions, phrasings "upgrade checksum", "lockfile checksum", "locked_checksum", "lockfile verify", "upgrade lockfile", "checksum mismatch upgrade", "upgrade ignores lockfile": **no existing report**. Closest neighbours, none the same bug:
		- [jdx/mise#15901 · http backend: checksum_url / checksum_expr are not checked when installing](https://github.com/jdx/mise/discussions/15901), open: a different gap; jdx answered "this was a real gap" and fixed it, a sign such reports land well.
		- [jdx/mise#10016 · `mise lock` and `mise upgrade` don't work in `locked=true` mode](https://github.com/jdx/mise/discussions/10016), closed: its fix ([jdx/mise#10111](https://github.com/jdx/mise/pull/10111)) made upgrade install "outside locked" mode, which may be where this gap began.
		- [jdx/mise#14885 · Should an existing mise.lock imply read-only installs?](https://github.com/jdx/mise/discussions/14885), closed: about writes to the lock, not checks.
	- mise main at `59d3f90f0` (2026-12-21) still resolves upgrades with `use_locked_version: false` in `src/cli/upgrade.rs`, so the bug is not fixed upstream. [jdx/mise#16974 · verify installed tools against mise.lock](https://github.com/jdx/mise/pull/16974) checks installed trees, not upgrade downloads.
- ## Complication
	- The draft as written would likely be closed. jdx/mise's [contributing guide](https://github.com/jdx/mise/blob/main/docs/contributing.md) says "Reports found by reading the source or by having an agent search the code will be closed", and asks AI-assisted reports to end with a disclosure line. The draft has a "Cause, as far as I can tell" section from reading the source, no disclosure line, and doesn't follow the bug form's three questions (what you were trying to do, what you ran, what happened).
	- A checksum bypass touches security. mise's [threat model](https://github.com/jdx/mise/blob/main/docs/security.md) says later installs reuse the lockfile's checksums, and its vulnerability policy says to email security reports privately, not post them. The gap is narrow, though: an attacker must already control the release asset, and it only bites when `mise upgrade` installs a version the lockfile already holds, which is not its usual job.
- ## Question
	- Post a revised report as a public jdx/mise issue, post the draft as is, email it to mise's security address, or send nothing?
- ## Recommendation
	- Post the revised report below as a public issue. It is a real bug from real use, with a short repro, and nobody has reported it. The revision fits mise's bug form, leads with the eza incident, drops the source-reading section and adds the disclosure line, so it is not closed on sight. The private channel isn't worth it: the attacker would already have to control the release asset, and mise's security policy closes reports that don't establish an impact.
- ## Options
	- ### Post the revised report as a public issue
		- Costs you: reading the text below once. The worker posts it with `gh issue create` from your account and watches for replies; a question from jdx would come back to you as a notice.
		- Risk: jdx may call it working as intended (upgrade picks new versions, so a lock check rarely applies) and close it. Low cost if so.
		- Reply `revise`.
	- ### Post the draft as is
		- Costs you: nothing more to read. Likely closed under the contributing rules quoted above, and missing the required disclosure line.
		- Reply `post`.
	- ### Email mise's security address instead
		- Private, so nothing is public before a fix. Costs you: the email goes from your address, the worker can't send it, so you would paste it yourself, and the policy may close it as low impact.
		- Reply `email`.
	- ### Send nothing
		- Costs you: nothing. Your machine is already covered by #899. Other users keep the gap until someone else finds it, and the draft stays in the dotfiles repo.
		- Reply `dont`.
- ## Evidence
	- The revised report the worker would post, title "`mise upgrade` installs a download that doesn't match the checksum in mise.lock":
		- ~~~markdown
		  ### What were you trying to do when you hit this?
		  Keep my tools current with `mise upgrade` while `mise.lock` pins each download's checksum. eza 0.23.5 (`vfox:eza`, from cargo-quickinstall) was locked. cargo-quickinstall republished that release asset with a new checksum. `mise install` refused the new download, as it should, but `mise upgrade` installed it and left the lockfile's old checksum in place.
		  
		  ### What you ran
		  A minimal repro with the `http:` backend, in a fresh `MISE_DATA_DIR` and `MISE_CONFIG_DIR`, with `MISE_CEILING_PATHS` set so no other config is read. Serve any tarball holding `bin/fake` with `python3 -m http.server` from a folder that holds `fake-1.0.0.tar.gz`.
		  
		  Global config:
		  ```toml
		  [tools]
		  "http:fake" = { version = "1.0.0", url = "http://127.0.0.1:8000/fake-{{ version }}.tar.gz", bin_path = "bin" }
		  ```
		  
		  Global `mise.lock`, with a checksum the download won't match:
		  ```toml
		  [[tools."http:fake"]]
		  version = "1.0.0"
		  backend = "http:fake"
		  
		  [tools."http:fake"."platforms.macos-arm64"]
		  checksum = "sha256:0000000000000000000000000000000000000000000000000000000000000000"
		  url = "http://127.0.0.1:8000/fake-1.0.0.tar.gz"
		  ```
		  
		  Then `mise install http:fake`, and `mise upgrade`.
		  
		  ### What happened
		  `mise install http:fake` fails, as expected:
		  ```
		  Checksum mismatch for file .../fake-1.0.0.tar.gz:
		  Expected: sha256:0000…
		  Actual:   sha256:56cd…
		  ```
		  `mise upgrade` succeeds: `Upgraded 1 tool: http:fake (none) → 1.0.0`, and the lockfile still says `0000…`. `vfox:eza` behaves the same way.
		  
		  I expected `mise upgrade` to refuse a download that doesn't match the lock entry for the same version and platform, as `mise install` does.
		  
		  ### Version
		  `mise 2026.12.14 macos-arm64 (2026-12-19)`
		  
		  *AI-assisted — Tool: Claude Code; model: anthropic/claude-opus-5-5; version: 2.1.353.*
		  ~~~
	- What changed from the draft: follows the bug form's headings; leads with the eza incident; drops the "Cause, as far as I can tell" and "Workaround" sections; adds the disclosure line.
	- jdx/mise bug form: `.github/ISSUE_TEMPLATE/bug.yml`, first field's hint: "Bug reports are only for problems you ran into while using mise. Reports found by reading the source or by having an agent search the code will be closed."
	- jdx/mise security policy, `SECURITY.md`: "We may close speculative, duplicate, or bulk reports that don't establish an impact on mise."
- ## My Decision
	- **Choice:**
		- no. don't file.
	- **Reason:**
		- this is a waste of my time. it sounds potentially relevant, but i have better uses of my time.  the amount of time it would take for me to validate this and word it in a way i'm comfortable with is out of sync with the value it would bring to the project or the amount of pain i feel. in general, i'm not going to submit bug reports to open source projects unless i'm already feeling enough pain because i've forked their repo to get around something.
- ## Outcome
	- Not filed. The draft in the dotfiles is marked not filed, and the general rule this decision set is [[My/AI/Rule/Report-Upstream-Only-From-a-Fork]]: an agent brings an upstream report only when codekiln keeps a fork for the problem. [codekiln/dotfiles#1005 · agents bring an upstream report only when codekiln keeps a fork](https://github.com/codekiln/dotfiles/issues/1005) carries it out.
