logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Claude/Desktop/How-To/Add-a-WSL-Folder-to-a-Session]], [[Claude/Desktop/Code]], [[GitHub/CLI/Q/Where-should-gh-store-its-token-on-WSL]]

- # Should I use [[WSL]] with [[Claude/Code]] on Windows, and how do I set it up?
	- Asked [[2026-12-13 Sun]], for a reader who knows Linux better than Windows. Tested on Windows 11 with WSL 2 (WSL 3.0.5), Ubuntu 24.04, Claude Code 2.1.346, and Claude Desktop 19.9903.1.
	- ## [[AI Answer]]
		- **Short answer:** if your projects use Linux tools, keep each repository on the Linux filesystem, under `~`, and run Claude Code inside WSL 2. You can run it from a WSL terminal or in a WSL session of the Claude Desktop Code tab. Run Claude Code natively on Windows only for Windows projects whose files live on `C:`. Keep the files on the same side as the tools: a Windows-side Claude working on `\\wsl.localhost\...` and a WSL-side Claude working on `/mnt/c/...` are both slow.
		- ### The choices
			- | Where Claude Code runs | Fits | Limits |
			  |---|---|---|
			  | Native Windows, from PowerShell or CMD | Windows projects on `C:` | No Bash sandboxing. Commands run in Git Bash if Git for Windows is installed, else in PowerShell. |
			  | `claude` in a WSL 2 terminal | Linux projects under `~`, tmux, sandboxing, plugins | Terminal only |
			  | A WSL session in the Desktop Code tab | Linux projects under `~`, when you want Desktop's diff view, side chats and session list | No plugins, a view-only file pane, and off by default on managed devices |
			  | Cowork | Documents and connectors on Windows | Can't attach a WSL folder |
			- The setup docs list Bash sandboxing as supported on WSL 2 and unsupported on native Windows and WSL 1. They say to pick "based on where your projects are located and which features you need" ([Set up on Windows](https://code.claude.com/docs/en/setup.md#set-up-on-windows)).
			- WSL 1 isn't supported by the Desktop WSL session, and the Linux binary fails on it with `Exec format error` ([Exec format error on WSL1](https://code.claude.com/docs/en/troubleshoot-install.md#exec-format-error-on-wsl1)). `wsl.exe -l -v` shows each distro's version, and `wsl --set-version <distro> 2` converts one.
		- ### Where the repository lives
			- Microsoft says to keep files on the filesystem of the OS whose tools you use. Its feature table marks performance across OS filesystems as weaker in WSL 2 than in WSL 1 ([File storage and performance across file systems](https://learn.microsoft.com/en-us/windows/wsl/filesystems#file-storage-and-performance-across-file-systems), [Comparing WSL 1 and WSL 2](https://learn.microsoft.com/en-us/windows/wsl/compare-versions)).
			- Tested on this machine, from WSL 2: writing 2,000 small files took 0.02 seconds under `/tmp` and 4.2 seconds under `/mnt/c`. Five recursive `grep` runs over them took 0.02 seconds and 5.7 seconds.
			- Slow reads across the boundary can also cut Claude Code's search short. On WSL, Claude Code may return "fewer-than-expected matches" while `claude doctor` still reports Search as OK. The fix is to move the project to `/home/` ([Slow or incomplete search results on WSL](https://code.claude.com/docs/en/troubleshooting.md#slow-or-incomplete-search-results-on-wsl)).
			- Working on WSL files from Windows "goes through a network filesystem, which is slow and breaks file watching" ([Claude Code Desktop in WSL](https://code.claude.com/docs/en/desktop-wsl.md)).
			- Use Linux git on Linux files. Git for Windows on a WSL repository fails on ownership, reports mode changes on executable files, and can write CRLF line endings. [[Claude/Desktop/How-To/Add-a-WSL-Folder-to-a-Session]] shows the tests.
		- ### Set up `claude` in a WSL terminal
			- Install it with the Linux installer from inside the distro, and launch it from the WSL shell ([Install in WSL](https://code.claude.com/docs/en/setup.md#install-in-wsl)).
			- WSL adds the Windows `PATH` to Linux's by default. If you install with npm, `which node` and `which npm` should print Linux paths. A path under `/mnt/c/` is the Windows Node.js, which causes `exec: node: not found`. The docs advise against turning off `appendWindowsPath`, because that stops WSL from running Windows programs ([npm install errors in WSL](https://code.claude.com/docs/en/troubleshoot-install.md#npm-install-errors-in-wsl)).
			- If sign-in opens no browser, or the browser fails on a `localhost` address, sign in through the login URL the terminal prints, then paste the code back. Setting `BROWSER` to a Windows browser's `.exe` under `/mnt/c` lets Claude Code open it next time ([OAuth login fails in WSL2](https://code.claude.com/docs/en/troubleshoot-install.md#oauth-login-fails-in-wsl2-ssh-or-containers)).
			- Bash sandboxing needs `bubblewrap` and `socat` in the distro: `sudo apt-get install bubblewrap socat`, then `/sandbox`. On Ubuntu, AppArmor can stop bubblewrap from starting ([Set up Bash sandboxing](https://code.claude.com/docs/en/sandbox-setup.md)). Untested here.
			- Clipboard images and voice mode need extra setup in WSL: [[Claude/Code/Q/How-do-I-configure-my-terminal-so-Claude-Code-can-paste-images-from-the-clipboard-when-it-runs-in-WSL-and-inside-tmux]], [[Claude/Code/Q/How-do-I-get-Claude-Code-voice-mode-recording-audio-when-it-runs-in-WSL]].
		- ### Set up a WSL session in the Desktop Code tab
			- Pick the distro under **WSL** in the environment selector, then a folder by its Linux path. The distro needs WSL 2 and `git` ([Claude Code Desktop in WSL](https://code.claude.com/docs/en/desktop-wsl.md)). [[Claude/Desktop/How-To/Add-a-WSL-Folder-to-a-Session]] has the steps.
			- Auto memory from a WSL session stays separate from memory saved outside WSL ([Desktop docs](https://code.claude.com/docs/en/desktop.md)).
			- On a device Desktop detects as organization-managed, for example one with `C:\Program Files\ClaudeCode\managed-settings.json`, WSL sessions are off. An administrator turns them on with the value `disableWslSessions` set to `false` under `HKLM\SOFTWARE\Policies\Claude`. A device that still refuses logs `[wslPolicyGate] denying WSL session` with a reason in `main.log` ([WSL sessions in Claude Code Desktop](https://code.claude.com/docs/en/admin-setup.md#wsl-sessions-in-claude-code-desktop)).
			- Claude Code inside WSL reads managed settings only from `/etc/claude-code`, unless `wslInheritsWindowsSettings: true` is deployed through the Windows registry or `C:\Program Files\ClaudeCode` ([`wslInheritsWindowsSettings`](https://code.claude.com/docs/en/settings-reference#wslinheritswindowssettings)).
			- Desktop 19.9903.1 also has settings titled "Delete idle SSH and WSL Code sessions", "SSH and WSL file downloads" and "SSH and WSL download mirror". They were found in the app and aren't in the docs.
		- ### Known problems
			- Each one is an open issue in anthropics/claude-code unless marked otherwise.
			- [Session started on a \\wsl.localhost folder runs on Windows instead of WSL · Issue #111955](https://github.com/anthropics/claude-code/issues/111955): a session that another session started on a `\\wsl.localhost` folder ran in Git Bash on Windows. It created a git worktree that neither Windows git nor WSL git could use. Run `uname -a` in a new session to check.
			- [A file edited through \\wsl.localhost is re-read on every turn, which restarts a stopped WSL distro · Issue #104453](https://github.com/anthropics/claude-code/issues/104453): after Windows-side Claude Code edits one file in WSL, every turn starts the distro again, even after `wsl --shutdown`.
			- [claude.ai account skills never load in WSL Code sessions · Issue #102813](https://github.com/anthropics/claude-code/issues/102813).
			- [Browser pane opens in WSL sessions, but the agent gets no mcp__Claude_Browser__* tools · Issue #107146](https://github.com/anthropics/claude-code/issues/107146).
			- [File preview for WSL sessions broken since 1.37937.1 · Issue #90063](https://github.com/anthropics/claude-code/issues/90063).
			- [Cowork (Windows): allow connecting folders that live in WSL · Issue #99303](https://github.com/anthropics/claude-code/issues/99303), closed as inactive: Cowork drops a WSL folder at send, whether given as a UNC path, a mapped drive, a `subst` drive or a symbolic link.
