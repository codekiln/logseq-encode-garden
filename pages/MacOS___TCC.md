logseq-entity:: [[Logseq/Entity/Software/Feature]]
see-also:: [[mise/Shim/Q/Why-does-macOS-ask-whether-mise-may-control-Codex-Computer-Use]], [[Claude/Desktop/Code/Q/Why does claude ask for access to control Codex Computer Use?]], [[ChatGPT/Computer Use]]

- # TCC: Transparency, Consent, and Control
	- The macOS privacy system behind the "wants access to…" prompts and the lists under System Settings → Privacy & Security.
	- ## Automation permission
		- One app sending Apple Events to another, to control it, needs an Automation grant. macOS asks once for each pair: *"A" wants access to control "B"*, with **Don't Allow** and **Allow**.
		- The answer is stored against the calling app's identity. For a bare command-line binary that identity is its file path, so a new path, such as a Homebrew upgrade to a new `Cellar/<version>` folder, asks again.
		- When one program starts and then turns itself into another while keeping the same process, macOS keeps recording the first one. A [[mise/Shim]] works this way: `~/.local/share/mise/shims/codex` is a link to the mise program, so running `codex` starts mise; mise picks the Codex version, turns its own process into Codex, and the prompt names mise.
		- Change an answer in System Settings → Privacy & Security → Automation. `tccutil reset AppleEvents` clears every Automation answer, for every app.
	- ## App data permission
		- Since macOS 15, a program that reads another app's private folders, under `~/Library/Containers` or `~/Library/Group Containers`, needs an app data grant. macOS asks: *"A" would like to access data from other apps.*
		- The prompt names the app responsible for the program, not the program. A command that [[Claude Code]] starts is charged to Claude Code, so the prompt says "claude" even when the reader was a tool such as the [[1Password/Dev/CLI]] `op`.
		- The log calls this service `kTCCServiceSystemPolicyAppData`.
		- [[Example]] [[MacOS/TCC/Decision/Let-Claude-Code-Reach-Other-Apps-Data]]
	- ## Reading what TCC decided
		- `log show --predicate 'subsystem == "com.apple.TCC"' --last 1h` lists each request with the app it was attributed to and whether it prompted.
