logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Person/Simon Spati]]
date-created:: [[2026]]

- # [Neomd](https://neomd.ssp.sh)
	- [ssp-data/neomd](https://github.com/ssp-data/neomd) — [[GitHub/Star]]s: 264 as of [[2026-08-07 Fri]]. MIT licensed.
	- Keyboard-first [[TUI]] email client: incoming mail renders as [[Markdown]], outgoing mail is composed in [[Neovim]] and converted to minimal HTML on send.
	- Written in [[Go]] on the [[Charm]] stack — Bubble Tea for the interface, [[Glamour]] for rendering, Lip Gloss for styling, goldmark for the Markdown-to-HTML step. The IMAP client is adapted from msgvault.
	- ## Screener
		- Takes the screener idea from [HEY](https://www.hey.com/how-it-works/): a message from an unknown sender waits in **ToScreen** and the sender gets classified exactly once, after which everything from that address routes on its own.
		- `I` / `O` / `F` / `P` sort a sender into Inbox, ScreenedOut, Feed, or PaperTrail — newsletters and receipts never reach the inbox in the first place.
		- The remaining folders follow [Getting Things Done](https://gettingthingsdone.com/): Waiting, Someday, and Scheduled (`Mw` / `Mm` / `Mc`), then Archive when a thread is finished. Filing stays shallow on purpose — search instead of a folder tree.
	- ## Headless mode
		- `neomd --headless` runs the screener as a daemon with no interface, watching the screener list files for changes via [[Syncthing]]. Meant for a NAS or homeserver, so the TUI on a laptop or phone opens onto mail that has already been sorted.
	- ## Away from the desk
		- Usable from a phone over SSH against that daemon. The project documents an Android setup through Termux; on [[iOS]] a terminal such as [[Blink Shell]] fills the same role.
	- ## Storage
		- Connects to IMAP and SMTP directly with no sync daemon and no local mailbox copy. Local state is limited to screener lists, history, a tracking-pixel scan cache and draft backups in `~/.cache/neomd/drafts/`.
	- ## Proton Mail
		- Works through Proton Mail Bridge, which serves IMAP on `127.0.0.1:1143` and SMTP on `127.0.0.1:1025`; the project's [Proton Mail Bridge guide](https://github.com/ssp-data/neomd/blob/main/docs/content/docs/configuration/proton-bridge.md) gives the account and folder settings.
		- Bridge uses a self-signed certificate. With `tls_cert_file` set to the exported Bridge certificate, neomd verifies it. Without it, a certificate failure on a loopback address is retried once with verification turned off (`InsecureLocalhostConfig` in `internal/mailtls/config.go`).
	- ## Security
		- Passwords can live in the OS keyring (`password = "keyring"`, macOS Keychain included); config files are expected at mode `0600`.
		- IMAP port 993 uses TLS, 143 uses STARTTLS, and other ports default to TLS unless `starttls = true`.
		- The terminal reader makes no HTTP requests, so tracking pixels do not fire, and known trackers are flagged. Opening the full HTML in a browser blocks scripts, frames and objects but loads remote images.
		- Links handed to the browser are limited to `http`, `https` and `mailto`; risky attachment extensions do not auto-open.
		- The README calls the project experimental. `SECURITY.md` says its review was run by [[Claude/Code]]. The release workflow pins GitHub Actions by tag, not commit SHA, and release binaries carry no signatures or attestations.
		- [[nvim]] swap, undo and backup files can keep a copy of a compose file (`neomd-*.md`) after neomd deletes it; setting `noswapfile`, `noundofile`, `nobackup` and `nowritebackup` on those buffers closes that.
	- ## Alternatives
		- [[ChatGPT/Deep-Research/Report/26/12/Choosing-a-Terminal-Email-Setup-for-LazyVim-and-Neovim]] compares neomd with [[Himalaya]], [[aerc]], [[NeoMutt]], [[nvim/Plugin/notmuch.nvim]] and [[mblaze]] for Markdown email written in [[LazyVim]].
