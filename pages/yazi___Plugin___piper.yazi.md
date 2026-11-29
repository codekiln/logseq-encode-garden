logseq-entity:: [[Logseq/Entity/Software/Plugin]]
see-also:: [[yazi/Plugin/fr.yazi]]

- # [piper.yazi](https://github.com/yazi-rs/plugins/tree/main/piper.yazi)
	- [[yazi]] previewer plugin that runs a shell command and shows its output in the preview pane. It lives in the official `yazi-rs/plugins` repository, is written in [[Lua]] under the MIT license, and needs yazi 26.8.15 or later.
	- A previewer rule in `yazi.toml` puts the command after `piper --`. piper runs it with `sh -c`, passes the hovered file as `$1` and the pane size as `$w` and `$h`, reads the output line by line, and kills the command once the pane is full. A large file costs one screenful of work.
	- Used in [dotfiles PR #233 ✨ feat(yazi): preview Ableton Live files as XML and JSON](https://github.com/codekiln/dotfiles/pull/233), pinned at rev `1ef5fe0`, to preview [[Ableton/File/.als]] and the other gzip XML formats through `gzip` and [[bat]], and [[Ableton/File/.amxd]] devices through [[jq]].
	- ## Security review 2026-11-29
	  author:: [[Anthropic/Model/Claude/5/5/Opus]]
		- Read [piper.yazi/main.lua at 1ef5fe0](https://github.com/yazi-rs/plugins/blob/1ef5fe02a6122f8f3bb47a41056aab3f4b8598bf/piper.yazi/main.lua), the rev PR #233 pins, and the `ya pkg` source in [[yazi]] 26.9.1, the installed version. The plugin is 81 lines. It opens no network connection and writes no files; it runs the command the rule supplies and renders its output.
		- ### A filename can't inject a shell command
			- piper passes the path as an argument to `sh -c '<rule>' sh <path>`, so the shell sees it only as `$1`. The rules in PR #233 quote `"$1"` and put `--` before it, so a file named `$(rm -rf ~).als` or `-n.als` is read as a file.
			- A rule that writes `$1` without quotes would split on spaces, which is a bug for whoever writes the rule, not a flaw in piper.
		- ### Escape sequences in a file don't reach the terminal
			- piper hands the command's output to `ui.Text.parse`, which runs it through the [ansi-to-tui 8.0.1](https://crates.io/crates/ansi-to-tui/8.0.1) parser. The parser turns color codes into styles and discards every other escape sequence, including OSC sequences such as OSC 52, which writes to the clipboard. [[Ratatui]] then draws cells, not raw output.
		- ### The `hash` in `package.toml` doesn't verify the download
			- `ya pkg install` clones the repository, checks out `rev`, copies the files, and then computes the hash and writes it back. It compares the stored hash only against an existing installed copy, to catch local edits before overwriting them. The hash is XXH3, which isn't a cryptographic hash.
			- What ties the install to reviewed code is `rev` alone.
		- ### A tag named like the rev would override the pin
			- `ya pkg` runs `git checkout <rev> --force`. In a scratch repository a tag named after a short SHA won over the commit, with only a warning; a tag named after the full 40-character SHA also won. A full SHA in `rev` doesn't close this.
			- Only someone with push access to `yazi-rs/plugins` could create such a tag, and that person could change `main` anyway. The repository has no tags today.
		- ### A small crafted file can make `bat` use about 1 GB of memory
			- piper reads whole lines, and so does `bat`. A 0.29 MB `.als` that expands to one 300 MB line with no newline drove `bat` to 994 MB of memory in one second, and piper would hold the same line again.
			- Inserting `fold -b -w 4096` between `gzip` and `bat` held the same file to 13 MB, because every line is cut at 4,096 characters before `bat` reads it. Ableton XML lines are much shorter than that, so real Sets preview the same. The longest line across 228 GitP Sets is 2,469 characters. PR #233 adds the `fold` in [471c674 🔒 fix(yazi): cut Ableton XML lines at 4,096 characters before bat](https://github.com/codekiln/dotfiles/pull/233/commits/471c674).
			- The risk needs a crafted file in a folder codekiln browses. Moving off the file stops the preview.
		- ### Upstream activity
			- [[yazi]]'s author maintains the repository, which has 637 stars and was last pushed 2026-11-10. The last change to `piper.yazi` is [f703392 feat: support new `stat` and `lstat`](https://github.com/yazi-rs/plugins/commit/f703392) from 2026-09-18.
