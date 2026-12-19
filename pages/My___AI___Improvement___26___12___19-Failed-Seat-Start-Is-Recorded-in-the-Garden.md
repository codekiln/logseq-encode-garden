logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- A failed start of a tmux seat with `tmux:ai-lazyvim` on macOS is written on this page, which any agent can open, instead of remaining in the session that hit it.
	- The launcher is unchanged. Two failures are on the record. On Bash 3.2, `mise run tmux:ai-lazyvim` exits before it opens a window, because `"${scope[@]}"` is unbound when that array is empty under `set -u`. With that expansion avoided, `set -m` in the non-interactive zsh wrapper leaves the agent and Neovim stopped. The panes look open, and sidekick reports nothing attached after its wait.
	- An agent that hits either failure says so in that minute, names the pane, and stops. A private copy of the task is not the fix.
- ## Why
	- [[Person/codekiln]] at 08:57 ET: "what is taking so long? this is unacceptable. also, sounds like many mistakes were made. file a process improvement record (not quite sure what this means or where to record the problems), but we need to make sure sovereignty principle applies here."
	- The time went into the launcher crash, a silent wait for sidekick, and a restart after both programs were found stopped. The agent pane was also waiting on an MCP server approval, which an agent does not answer.
	- [[My/Principle/Own-the-System-Around-the-Models]] is the sovereignty test: a correction has to keep working after swapping the model, the harness, or the machine. A patch on one Mac, in one harness's transcript, fails that test.
- ## Where it lives
	- This page. Its week line is on [[My/AI/Improvement]].
	- The failures are in [tmux:ai-lazyvim](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/mise/tasks/tmux/executable_ai-lazyvim). This change does not edit that task.
	- `set -m` is there so the pane's command is the program, per [Run tmux agents in systemd scopes](https://github.com/codekiln/dotfiles/blob/main/openspec/changes/archive/2026-12-19-run-tmux-agents-in-systemd-scopes/design.md). A test fails if it is removed. The empty-array case is the same Bash-before-4.4 trap already named in [Attribute privileged brew failures](https://github.com/codekiln/dotfiles/blob/main/openspec/changes/archive/2026-09-02-attribute-privileged-brew-failures-36/design.md).
	- [[My/AI/Rule/Store memory where every agent can read it]] is why the record is a garden page.
- ## How it is checked
	- There is no mechanical check yet. The next change to `tmux:ai-lazyvim` needs a test that Bash 3.2 still opens the window when `scope` is empty, and that on macOS zsh the agent and Neovim are not stopped.
	- Until that test exists, `ps` on the new panes is the check. A stopped process, shown as `T`, or the line `scope[@]: unbound variable`, means these failures are still live.
