see-also:: [[Claude/Code/Q/Should-I-use-WSL-with-Claude-Code-on-Windows]], [[Claude/Desktop/Code]], [[Claude/Cowork/Q/What can Claude Cowork do that Claude Code can't do, and vice versa?]], [[GitHub/CLI/Q/Where-should-gh-store-its-token-on-WSL]]

- # How to add a folder that lives in [[WSL]] to a [[Claude/Desktop]] session
	- ## Goal
		- Your repository lives in Linux, at a path like `~/projects/my-repo`, and you want a [[Claude/Desktop/Code]] session or a [[Claude/Cowork]] session on Windows to work in it.
		- The Code tab can run the whole session inside Linux. Cowork can't attach a Linux folder, so give it a Windows copy.
	- ## What WSL is, for this purpose
		- WSL 2 (Windows Subsystem for Linux) runs a real Linux kernel in a lightweight virtual machine next to Windows. Each installed Linux system is a *distribution*, or *distro*, with its own name, such as `Ubuntu-24.04`, and its own ext4 filesystem.
		- Windows apps can't open that filesystem as a local disk. They reach it over a network-style share that WSL serves, so Windows sees your Linux home as `\\wsl.localhost\<distro>\home\<user>`. The older name `\\wsl$\<distro>\...` points to the same place. A path that starts with `\\` is a UNC path, which is Windows' notation for a network share.
		- In File Explorer, the share appears in the left sidebar as **Linux** with a penguin icon, and each distro is a folder under it. From a WSL shell, `explorer.exe .` opens File Explorer at the current directory ([Microsoft: View your current directory in Windows File Explorer](https://learn.microsoft.com/en-us/windows/wsl/filesystems#view-your-current-directory-in-windows-file-explorer)).
		- Going the other way, Linux sees the Windows `C:` drive at `/mnt/c`.
	- ## Find the distro name and the Windows form of your path
		- Run these in the WSL shell, in the folder you want to add:
		  ~~~sh
		  echo "$WSL_DISTRO_NAME"    # the distro you are in, e.g. Ubuntu-24.04
		  wsl.exe -l -v              # every distro, its state, and WSL version 1 or 2; * marks the default
		  pwd                        # the Linux path, e.g. /home/<user>/projects/my-repo
		  wslpath -w "$PWD"          # the same folder as Windows sees it
		  ~~~
		- `wslpath -w` prints `\\wsl.localhost\<distro>\home\<user>\projects\my-repo`. `wslpath -u` converts in the other direction, for example `C:\Windows` to `/mnt/c/Windows`.
		- `wsl.exe -l -v` prints UTF-16 text. Piped into a Linux tool, it shows a space between every letter, so read it on the terminal or pipe it through `iconv -f utf-16le -t utf-8`.
		- The Code tab's WSL environment needs version `2` in the `VERSION` column.
	- ## A Claude Code session in the Desktop Code tab
		- Run the session inside the distro. Claude Code, its tools, and git then run in Linux against Linux paths. The [Claude Code Desktop in WSL](https://code.claude.com/docs/en/desktop-wsl.md) page covers this setup.
		- Steps
			- Start a new session in the Code tab.
			- Open the environment selector under the prompt box. Your WSL 2 distros are listed under **WSL**. Pick the one that holds the folder.
			- The session starts in the distro's home directory. Use the folder picker to choose the project. It browses inside the distro, so you type or pick a Linux path such as `/home/<user>/projects/my-repo`.
			- Trust the folder when Desktop asks. Desktop records trust separately for each distro and folder, so a folder you trusted on Windows or in another distro asks again.
		- If you pick the folder from the normal Windows folder picker as `\\wsl.localhost\<distro>\...`, Desktop reopens it inside that distro ([Start a WSL session](https://code.claude.com/docs/en/desktop-wsl.md#start-a-wsl-session)). Untested here.
		- Check where a session runs before you trust it: `uname -a` prints `Linux` in a WSL session and `MINGW64` in Git Bash on Windows. A session that another session started on a `\\wsl.localhost\...` folder ran on Windows and made a git worktree neither git could use ([Session started on a \\wsl.localhost folder runs on Windows instead of WSL · Issue #111955](https://github.com/anthropics/claude-code/issues/111955), open).
		- The distro needs `git` installed. WSL 1 is unsupported.
		- What a WSL session lacks, per the [same page](https://code.claude.com/docs/en/desktop-wsl.md#what-works-in-a-wsl-session):
			- Plugins.
			- Editing in the file pane, which is view-only, so ask Claude to make the edit.
			- Possibly the integrated terminal and connectors, which are rolling out separately.
			- Possibly attachments other than images.
		- On an organization-managed Windows device, WSL sessions are off until an administrator turns them on ([WSL sessions in Claude Code Desktop](https://code.claude.com/docs/en/admin-setup.md#wsl-sessions-in-claude-code-desktop)).
		- ### Add a second WSL folder to a running session
			- In a WSL session, the **+** menu's **Add folder** should browse the same distro. Untested here.
			- Adding a `\\wsl.localhost\...` folder to a session that runs on Windows is undocumented, and untested here. The Claude Code CLI refuses UNC shares as working directories but says "Mapped drive letters and `\\wsl$` paths don't count as network paths" ([Working directory is a network path](https://code.claude.com/docs/en/errors.md#working-directory-is-a-network-path)). Open the WSL folder in a WSL session instead.
	- ## A Cowork session
		- Cowork can't attach a folder that lives in WSL. Copy the files to a Windows folder, such as one under `C:\Users\<user>`, and attach that, or work on the WSL folder in a Code tab WSL session.
		- Cowork rejects UNC paths, including `\\wsl.localhost\<distro>` and `\\wsl$\<distro>`. The docs for the Claude Desktop edition that runs on third-party model providers say to map the share to a drive letter and attach the drive ([Claude Desktop local access: WSL](https://claude.com/docs/third-party/claude-desktop/local-access.md#wsl)). The standard [Cowork help article](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork) says nothing about WSL.
		- A user tested every alias in the standard app, Claude Desktop 2.19675.0.0 and 2.42304.0.0, in [Cowork (Windows): allow connecting folders that live in WSL · Issue #99303 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/99303):
			- A subfolder of a `\\wsl.localhost\...` path was refused with "Network (UNC) paths are not supported here."
			- A typed `\\wsl.localhost\...` path, a drive mapped with `net use W: \\wsl.localhost\<distro>`, a `subst` drive, and a Windows symbolic link to the WSL folder were all accepted by the picker. Sending the message then failed with "Some folders couldn't be added. They were removed from this message."
			- The issue was closed as inactive on 2026-12-10, with no maintainer reply. [Cowork: Folder does not support UNC under Windows · Issue #45297](https://github.com/anthropics/claude-code/issues/45297) is still open.
		- In another report, typing `\\wsl.localhost\<distro>\home\<user>\...` into **Add folders to this session** gave a Windows "Network Error: Windows cannot access" dialog. At the same moment, PowerShell's `Test-Path` returned `True` for that path.
		- Tested on this machine: `net use W: \\wsl.localhost\<distro> /persistent:no` succeeded, `cmd` could `cd` into `W:\tmp`, and `net use W: /delete` removed the mapping. Attaching `W:` in Cowork is untested here.
	- ## What breaks when Windows tools work on Linux files
		- These apply when a session runs on Windows against `\\wsl.localhost\...` or a drive mapped to it. A WSL session in the Code tab avoids them.
		- ### Speed and file watching
			- Microsoft recommends storing files on the filesystem of the OS whose tools do the work, and lists cross-OS file performance as weaker in WSL 2 than in WSL 1 ([File storage and performance across file systems](https://learn.microsoft.com/en-us/windows/wsl/filesystems#file-storage-and-performance-across-file-systems), [Comparing WSL 1 and WSL 2](https://learn.microsoft.com/en-us/windows/wsl/compare-versions)).
			- Anthropic says working on WSL files from Windows "goes through a network filesystem, which is slow and breaks file watching" ([Claude Code Desktop in WSL](https://code.claude.com/docs/en/desktop-wsl.md)).
			- Tested on this machine: a Windows `FileSystemWatcher` on a `\\wsl.localhost\...` folder saw nothing in 20 seconds while Linux wrote a file into it.
		- ### Shells
			- A local Code tab session on Windows runs its commands with Windows tools. `cmd.exe` refuses a UNC folder as its current directory: "CMD does not support UNC paths as current directories". PowerShell and Git Bash accept one. Tested on this machine.
		- ### git
			- Each OS has its own git. Use Linux git on Linux files. Tested with Git for Windows against a repository on the Linux side:
			- Git for Windows refuses the repository with `fatal: detected dubious ownership`, because the files' owner is a Linux user. Adding the path to `safe.directory` in the Windows git config gets past it.
			- It reports every executable file as changed, with `old mode 100755` and `new mode 100644`. Windows sees no execute bit on Linux files.
			- It warns that the repository "is incompatible with fsmonitor".
			- The Git for Windows installer on this machine had set `core.autocrlf=true` in its system config. A file it checked out into the Linux folder had CRLF line endings. Linux git with `core.autocrlf=input` showed no change, but Linux tools see the `\r` characters. Microsoft suggests a `.gitattributes` file or turning off line-ending conversion on the Windows side ([Git line endings](https://learn.microsoft.com/en-us/windows/wsl/tutorials/wsl-git#git-line-endings)).
		- ### Permissions
			- A Windows app writing through `\\wsl$` acts as the distro's default user, and new files take that user's `umask`, usually `022` ([Accessing Linux files from Windows](https://learn.microsoft.com/en-us/windows/wsl/file-permissions)). Tested: a file Windows git created came out `-rw-r--r--`, owned by the default user.
	- ## When to run Claude Code in a WSL terminal instead
		- Run `claude` in a WSL terminal when you need something a Desktop WSL session lacks:
			- plugins
			- Bash sandboxing, which on Windows needs WSL 2 ([Sandboxing](https://code.claude.com/docs/en/sandboxing.md))
			- tmux
			- folders added with `--add-dir` or `/add-dir` as Linux paths
		- Install it inside the distro with the Linux installer and start it from the WSL shell ([Install in WSL](https://code.claude.com/docs/en/setup.md#install-in-wsl)).
		- Cowork has no Linux build, so it works only on the Windows copy.
