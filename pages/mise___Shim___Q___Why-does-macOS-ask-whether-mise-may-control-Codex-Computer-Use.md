logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[MacOS/TCC]], [[Claude/Desktop/Code/Q/Why does claude ask for access to control Codex Computer Use?]]

- # Why does macOS ask whether "mise" may control "Codex Computer Use"?
	- ## [[AI Answer]]
		- **Short answer:** an agent started [[Codex/CLI]] through mise's `codex` link, so macOS counts the running Codex as mise, and Codex asks for [[ChatGPT/Computer Use]] at the end of each turn.
		- ### How an agent started Codex, step by step
			- 1. In `~/.local/share/mise/shims`, a folder on the agent's PATH, mise puts a link named `codex`. The link points to the mise program itself, `/opt/homebrew/bin/mise`; `ls -l ~/.local/share/mise/shims/codex` shows it. mise calls these links shims: [[mise/Shim]].
			- 2. When an agent runs `codex`, the link starts mise.
			- 3. mise picks the Codex version for the folder, then turns its own process into Codex.
			- 4. So macOS still counts that process as mise, not Codex.
			- 5. `~/.codex/config.toml` has a `notify` line that calls the Codex Computer Use helper at each turn's end. That helper, `com.openai.sky.CUAService`, is the part of [[ChatGPT/Computer Use]] that controls the screen. It asks macOS on behalf of whoever called it, which is mise, so the [[MacOS/TCC]] prompt names mise.
		- ### Why it came back after I answered it
			- macOS stores the answer for one path, `/opt/homebrew/Cellar/mise/<version>/bin/mise`. I clicked Don't Allow at 08:04:55 on 2026-12-18 for `mise/2026.12.10`; the upgrade to `2026.12.11` gave mise a new path, and the prompt came back at 14:26:03.
			- Allow would let mise, the program at that path, control the helper that controls my screen. Every program started the same way, through one of the links in `~/.local/share/mise/shims`, is counted as mise too, so any of them could then drive Computer Use.
		- ### What stops it
			- [codekiln/dotfiles#672 fix(tmux:ai-lazyvim): start agents past the mise shim](https://github.com/codekiln/dotfiles/pull/672) makes `tmux:ai-lazyvim` start Codex from the file that `mise which codex` names, so mise never runs first and macOS records the program as Codex. In the test at 14:36, Codex started from `installs/codex/0.178.0/bin/codex`, its turn ended, the request was attributed to `com.openai.sky.CUAService`, and no prompt appeared.
			- An agent that types `codex` itself, such as `codex exec`, still starts mise through the link: [codekiln/dotfiles#670 A codex exec an agent runs through the mise shim still makes macOS ask for Automation access](https://github.com/codekiln/dotfiles/issues/670) tracks it.
		- ### Evidence
			- The TCC log, read with `log show --predicate 'subsystem == "com.apple.TCC"'`: a prompt for "Codex Computer Use by mise" at 2026-12-17 21:30:03, answered Don't Allow at 08:04:55 for `/opt/homebrew/Cellar/mise/2026.12.10/bin/mise`, and a new prompt at 14:26:03 for `/opt/homebrew/Cellar/mise/2026.12.11/bin/mise`. Codex started by its real path and the desktop app resolved to `com.openai.sky.CUAService` or `com.openai.codex` and never prompted.
			- The 14:26:03 prompt came 0.19 s after a `codex exec` session in `codekiln/sitesync` ended its turn at 19:26:02.956Z.
			- Where mise turns itself into the tool: `src/cli/exec.rs` line 1067 in [jdx/mise](https://github.com/jdx/mise/blob/c275493fadb8885293d87f88824a2307474a9ae6/src/cli/exec.rs#L1067). That line replaces the running mise with the tool's program inside the same process, so the process macOS recorded never changes.
			- Found by `ghi-664-codex-no-automation-prompt`, a Claude Code worker under `dot-manager`, while fixing [codekiln/dotfiles#664 A terminal Codex that an agent starts makes macOS ask for Automation access to Codex Computer Use](https://github.com/codekiln/dotfiles/issues/664).
		- If the prompt appears, Don't Allow is safe, and nothing depends on it; change it later in System Settings → Privacy & Security → Automation → mise → Codex Computer Use.
