see-also:: [[WezTerm]], [[Windows]], [[1Password/Dev/CLI]]

- [[2026-12-13 Sun]]
	- I'm using [[WezTerm]] on [[Windows]] with WSL2, and today kept showing me places where it doesn't yet do what Windows Terminal does. I don't want one-off fixes: each of these should become a change in my dotfiles, so any Windows machine they're applied to is set up the same way.
	- ## Opening other shells
		- WezTerm opens straight into the WSL distribution, but PowerShell and Command Prompt aren't one step away the way they are in Windows Terminal's new-tab menu. This seems strange to me.
			- [[AI/Response]] The dotfiles' `wezterm.lua` sets `default_domain` to the WSL distribution and defines no `launch_menu`. A launch menu listing PowerShell, Command Prompt and the WSL distribution would give WezTerm the same choice Windows Terminal offers.
	- ## Admin shells
		- I needed an admin prompt to run `manage-bde -status C:`.
			- [[AI/Response]] Called from WSL as `manage-bde.exe`, it fails with "An attempt to access a required resource was denied": WezTerm and WSL run without admin rights, and a single WezTerm tab can't be elevated on its own.
			- [[AI/Response]] In Windows Terminal, Ctrl+Click on a profile in the new-tab menu opens it as administrator, in a new window.
			- [[AI/Response]] Windows 11 ships its own `sudo`, off by default, under Settings → System → For developers. In inline mode it could run an admin command from a WezTerm PowerShell tab and print the output there. Whether it works when called from WSL is untested. Turning it on is itself an admin step, so a dotfiles change would treat it like the installers that ask for UAC.
	- ## Pasting into Claude Code
		- Text I copied from the Windows Terminal admin prompt pastes fine into Notepad, but pasted into [[Claude Code]] inside [[tmux]] inside WezTerm with Ctrl+V it arrives as a single space. Pasting a screenshot into Claude Code also stopped working, though it worked earlier in the day.
			- [[AI/Response]] Likely cause for the text: WezTerm's paste key on Windows is Ctrl+Shift+V, and a plain Ctrl+V reaches Claude Code as its image-paste key. Not yet confirmed.
			- [[AI/Response]] Fallback for screenshots: the Snipping Tool also saves every snip to `Pictures\Screenshots` in the Windows profile, and Claude can read the newest file from WSL.
	- ## 1Password CLI from WSL
		- On the Mac, the [[1Password/Dev/CLI]] signs in through the desktop app. I have "Integrate with 1Password CLI" turned on in the Windows app, but wasn't sure it would reach WSL.
			- [[AI/Response]] It doesn't reach a Linux `op` installed inside WSL. 1Password's page on the app integration says the integration "authenticates over a local connection to the 1Password app on your Windows host, so it isn't available to a CLI binary installed inside the Linux side of WSL", and recommends installing the CLI on Windows and calling `op.exe` from the WSL shell ([1Password · CLI app integration](https://www.1password.dev/cli/app-integration/)).
			- [[AI/Response]] Candidate dotfiles change: `winget` entries for the 1Password app and its CLI, and an `op` script on the WSL `PATH` that passes everything to `op.exe`, so scripts and mise tasks get it too, not only interactive shells.
