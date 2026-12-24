logseq-entity:: [[Logseq/Entity/Software/Project]]
see-also:: [[Superwhisper]], [[Mac/App/SuperWhisper]], [[Mac/How-To/Dictate-With-Superwhisper]]

- # Superwhisper CLI
	- The command line of [[Superwhisper]]'s macOS app: it reads and searches the app's transcription history, and asks the running app to record or to transcribe a file. Closed source; its releases are in [superultrainc/superwhisper-cli-release](https://github.com/superultrainc/superwhisper-cli-release). Docs: [Superwhisper CLI](https://superwhisper.com/docs/get-started/cli.md).
	- Superwhisper for Linux has a command of the same name, `superwhisper`, with different commands; see [[Omarchy/How-To/Dictate-With-Superwhisper]].
- ## Installation
	- [[My/Dotfiles]] install it on macOS through [[mise]], as `"github:superultrainc/superwhisper-cli-release" = { version = "latest", os = ["macos"] }` in [chezmoi/dot_config/mise/config.toml](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/mise/config.toml). mise checks the tarball against the release's `checksums.txt`.
	- Without the dotfiles, upstream's `install.sh` downloads the same tarball.
- ## How it behaves, read from version 0.2.0 on [[2026-12-24 Thu]]
	- `superwhisper transcribe FILE` hands the file to the running app through a `superwhisper://` link, prints nothing and exits 0. File transcription needs Superwhisper Pro.
	- `superwhisper read --json` prints the newest recording, with `id`, `datetime`, `rawResult`, `llmResult`, `fromFile` and `modeName`. `superwhisper history --json` lists recent ones the same way.
	- `record`, `start` and `stop` drive the app's own recording, which pastes the text into the focused window.
	- It reads the app's database in `~/Library/Application Support/superwhisper/database/`. Before the app has run, every read fails with `Database not found`.
	- LazyVim's `<leader>v` uses `transcribe` and `read --json`: [[Mac/How-To/Dictate-With-Superwhisper]].
