logseq-entity:: [[Logseq/Entity/Software/Project]]
see-also:: [[Key/Caps-Lock]], [[Key/Escape]], [[Rust/Idea/26/12/My-Own-Cross-Platform-Key-Remapper]], [[LazyVim/Q/How-Do-I-Map-Caps-Lock-to-Escape-Across-Platforms]]

- # [ESCAPS](https://github.com/codekiln/escaps)
	- [[GitHub/Star]]: 0 (checked [[2026-12-21 Mon]]). The repository is private until codekiln has reviewed it.
	- Makes [[Key/Caps-Lock]] send [[Key/Escape]], and nothing else, on [[Omarchy]] and macOS. Holding Caps Lock holds Escape, which repeats as the Escape key does. The name is Escape + Caps.
	- It runs no program. On Omarchy it is a six-line udev hardware database file that makes the Linux kernel report Escape for the Caps Lock key. On macOS it is a launch agent that runs Apple's `hidutil` once at login. It reads no configuration and depends on nothing outside the operating system.
	- A prototype as of [[2026-12-21 Mon]]. The Linux file's matching is tested without root; it has not yet been installed on a live keyboard, and the macOS file has not run on a Mac.
	- ## Why it has no program
		- Every remapper in [[ESCAPS/Report/26/12/How-Existing-Key-Remappers-Are-Built]] keeps a privileged program running that reads every key. A fixed one-to-one mapping decides nothing as keys arrive, so the operating system's own key table can hold it. Code that never runs can't be attacked and needs no proof.
		- The reasoning, the threat model and two open questions for codekiln are in the design: [propose-escaps design.md](https://github.com/codekiln/escaps/blob/main/openspec/changes/propose-escaps/design.md).
	- ## Where things are
		- The proposal: [openspec/changes/propose-escaps](https://github.com/codekiln/escaps/tree/main/openspec/changes/propose-escaps).
		- The mapping files: [linux/90-escaps.hwdb](https://github.com/codekiln/escaps/blob/main/linux/90-escaps.hwdb) and [macos/io.github.codekiln.escaps.plist](https://github.com/codekiln/escaps/blob/main/macos/io.github.codekiln.escaps.plist).
		- Install and undo commands: [docs/installation.md](https://github.com/codekiln/escaps/blob/main/docs/installation.md).
		- Wiring it into the dotfiles' installs: [codekiln/dotfiles#861 Wire ESCAPS into the Omarchy privileged install and the macOS setup](https://github.com/codekiln/dotfiles/issues/861).
