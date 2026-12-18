logseq-entity:: [[Logseq/Entity/Decision]]
status:: open
asked-by:: macOS, researched by `ghi-664-codex-no-automation-prompt`, [[Claude/Code]]
date:: [[2026-12-18 Fri]]

- # When macOS asks whether "mise" may control "Codex Computer Use", should I click Allow or Don't Allow?
	- ## Why it's mine
		- The prompt is a [[MacOS/TCC]] privacy dialog on my screen, and only my click answers it. Agents must never click it or change privacy settings for me.
		- macOS raises it when an agent starts Codex through the mise shim. `ghi-664-codex-no-automation-prompt`, a Claude Code worker under `dot-manager`, found the cause while fixing [codekiln/dotfiles#664 A terminal Codex that an agent starts makes macOS ask for Automation access to Codex Computer Use](https://github.com/codekiln/dotfiles/issues/664).
	- ## Situation
		- Agents start [[Codex/CLI]] through `~/.local/share/mise/shims/codex`, a [[mise/Shim]]. The shim runs the real Codex in place with `exec`, so macOS still sees the process as mise.
		- `~/.codex/config.toml` has a `notify` line that calls the Codex Computer Use helper at each turn's end. That helper, `com.openai.sky.CUAService`, is the part of [[ChatGPT/Computer Use]] that controls the screen. It asks macOS on behalf of whoever called it, which is mise.
	- ## Complication
		- macOS stores my answer for one path, `/opt/homebrew/Cellar/mise/<version>/bin/mise`. I clicked Don't Allow at 08:04:55 for `mise/2026.12.10`; the upgrade to `2026.12.11` gave mise a new path, and the prompt came back at 14:26:03. It will come back after each mise upgrade until the fix lands.
		- Allow grants that mise binary Automation over the screen-control helper. Every tool I run through a mise shim counts as mise, so any of them could then drive Computer Use.
	- ## Question
		- What should I click when the prompt appears before the fix lands?
	- ## Answer
		- Don't Allow. Codex keeps working, and the ChatGPT desktop app's own Computer Use is untouched, because macOS attributes it to `com.openai.codex`. The only thing blocked is the turn-end call from a Codex started through the shim.
		- The fix keeps the prompt from appearing at all: `tmux:ai-lazyvim` starts the binary that `mise which codex` names instead of the shim. In `ghi-664-codex-no-automation-prompt`'s test at 14:36, Codex started from `installs/codex/0.178.0/bin/codex`, its turn ended, the request was attributed to `com.openai.sky.CUAService`, and no prompt appeared. A Codex an agent runs by hand through the shim, such as `codex exec`, isn't covered yet; it gets a follow-up issue.
	- ## Options
		- `deny`: click Don't Allow. **Recommended.**
			- Nothing that runs through a mise shim can control Computer Use.
			- The prompt may return once after each mise upgrade until the fix covers every way Codex starts.
		- `allow`: click Allow.
			- The turn-end call from a shim-started Codex goes through.
			- Every tool run through a mise shim can send Apple Events to the helper that controls my screen, until the next mise upgrade drops the grant and asks again.
	- ## Evidence
		- The TCC log, read by `ghi-664-codex-no-automation-prompt` with `log show --predicate 'subsystem == "com.apple.TCC"'`: a prompt for "Codex Computer Use by mise" at 2026-12-17 21:30:03, answered Don't Allow at 08:04:55 for `/opt/homebrew/Cellar/mise/2026.12.10/bin/mise`, and a new prompt at 14:26:03 for `/opt/homebrew/Cellar/mise/2026.12.11/bin/mise`. Codex started by its real path and the desktop app resolved to `com.openai.sky.CUAService` or `com.openai.codex` and never prompted.
		- The 14:26:03 prompt came 0.19 s after a `codex exec` session in `codekiln/sitesync` ended its turn at 19:26:02.956Z.
		- The shim's `exec`: `src/cli/exec.rs` in [jdx/mise](https://github.com/jdx/mise/blob/c275493fadb8885293d87f88824a2307474a9ae6/src/cli/exec.rs#L1067), which calls `exec::Command::new(program).args(&args).exec()`.
		- The same kind of prompt for Claude Code, and what Codex Computer Use is: [[Claude/Desktop/Code/Q/Why does claude ask for access to control Codex Computer Use?]]
		- To change an answer later: System Settings → Privacy & Security → Automation → mise → Codex Computer Use.
	- ## My Decision
		-
