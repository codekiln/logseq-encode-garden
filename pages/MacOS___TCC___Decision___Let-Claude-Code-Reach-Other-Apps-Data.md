logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-22 09:10 EST
asked-by:: `tcc-other-apps-data-prompt`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Let-Claude-Code-Reach-Other-Apps-Data")`
date:: [[2026-12-18 Fri]]

- # Should Claude Code keep "Don't Allow" for reaching other apps' data?
	- ## Recommendation
		- Keep **Don't Allow**. Reply `deny`.
		- No agent step needs another app's data. The one program that asked, the [[1Password/Dev/CLI]] `op`, was started by my own shell startup only to rebuild Tab completion, and the dotfiles fix moves that to the first time I press Tab after `op`. Allowing would give every Claude Code session, and every command it runs, quiet access to every app's private files.
	- ## Situation
		- At 15:33 on [[2026-12-18 Fri]], macOS asked: *"claude" would like to access data from other apps. Claude Code asks for this when it, or a command or plugin it runs, reaches another app's files.* No agent warned me first.
		- I clicked **Don't Allow** at 15:34:12. The [[MacOS/TCC]] log records it as `authValue=0` (denied) for `com.anthropic.claude-code`.
		- At 08:57 the same day I clicked **Allow** for the same request from an older `op` (2.40.0). The 15:34 answer replaced it.
	- ## Complication
		- The process that reached the other app's data was `op` 2.44.0, installed by [[mise]]. It looks inside 1Password's group container in `~/Library/Group Containers/` to find the [[1Password]] desktop app. macOS charges that to the app that started it: a [[Claude/Desktop/Code]] scheduled task, whose first command opened a zsh shell.
		- That shell ran `~/.config/zsh/workstation.zsh` from my dotfiles. Its lines 76–84 run `op completion zsh` whenever `op` looks newer than the cached completion file, which happens after every mise upgrade:
			- ```zsh
			  if [[ ! -f "$_op_completion_cache" ]] || [[ "$(command -v op)" -nt "$_op_completion_cache" ]]; then
			    op completion zsh >| "$_op_completion_cache"
			  fi
			  ```
		- The completion file was rewritten at 15:34:12, the second I answered: `op` waited on the prompt.
		- The task's own command was harmless: `cd` into a repository, then `git status` and `git pull`.
		- `tcc-other-apps-data-prompt`, a Claude Code worker under `dot-manager`, asks. It found what raised the prompt and is fixing the cause in my dotfiles.
		- The answer is a macOS privacy grant for every Claude Code session on this Mac. An agent may not change Privacy & Security settings, and only I can weigh that access.
	- ## Question
		- Keep the denial, or open Privacy & Security and allow Claude Code to reach other apps' data?
	- ## Options
		- Keep **Don't Allow**. **Recommended.** Reply `deny`.
			- Nothing to do: your 15:34 answer stands, and macOS won't ask Claude Code again.
			- An `op` an agent starts can't talk to the 1Password app, so `op` commands that need an unlock fail in agent shells. No agent runs `op` today; a search of every Claude Code transcript from 2026-12-17 and 2026-12-18 found none.
			- An agent that one day needs a file from another app gets "Operation not permitted" instead of a prompt. The new dotfiles rule tells agents to get such a file another way, such as an export you save to `~/Downloads`.
		- Allow it in System Settings → Privacy & Security, where I change the answer. Reply `allow`.
			- `op` started by an agent can reach the 1Password app.
			- Every Claude Code session, and every command, hook or plugin it runs, can then read other apps' containers, such as Messages, Notes or ChatGPT, with no prompt.
	- ## Evidence
		- The [[MacOS/TCC]] log at 15:33:16, from `log show --predicate 'subsystem == "com.apple.TCC"'`: service `kTCCServiceSystemPolicyAppData`; responsible `com.anthropic.claude-code`, Claude Desktop's bundled `claude.app`; accessing `com.1password.op` at `~/.local/share/mise/installs/1password-cli/2.44.0/op`; `AUTHREQ_RESULT ... authValue=0, authReason=2` at 15:34:12.
		- `ls -l ~/.cache/zsh/op-completion.zsh`: modified 15:34:12.
		- The rule agents now follow, and the hook that checks it: [[My/AI/Rule/Warn-Me-Before-Reaching-Another-Apps-Data]].
		- Not yet seen: no `op` command run by an agent has failed under the denial, because none ran.
	- ## My Decision
		-
