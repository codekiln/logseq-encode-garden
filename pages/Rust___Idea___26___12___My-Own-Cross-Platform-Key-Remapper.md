tags:: [[Idea]]
date-created:: [[2026-12-20 Sun]]
see-also:: [[Rust]], [[Key/Caps-Lock]], [[Key/Escape]], [[Key/Control]], [[chezmoi]], [[tmux]], [[Omarchy]]

- # My own cross-platform key remapper in Rust
	- A single [[Rust]] binary that remaps keys the same way on Omarchy, macOS, Windows and WSL, from one config file in my dotfiles. My own version of AutoHotkey or Karabiner, meant to work across platforms, be dotfiles compatible, and be friendly with terminals and tmux.
	- The case that started it: Caps Lock as [[Key/Escape]] on every machine I use. The smallest version is a program that does only that one thing. [[LazyVim/Q/How-Do-I-Map-Caps-Lock-to-Escape-Across-Platforms]] covers the mapping with today's tools.
	- [[My Note]] [[2026-12-20 Sun]]
		- Maybe I can just make a single program that just does that. Actually, that would be pretty cool. It would be just a single Rust binary that accomplished that one thing. Or maybe I could make my own Rust binary, which was like my own version of AutoHotkey or Karabiner or whatever these kinds of things are. Except it's meant to work across platforms, be dotfiles compatible, and be friendly with terminals and tmux. Record that as an idea too. I think Claude in Chrome needs to do a ChatGPT deep research about this in chat mode in order to figure out what the precedent exists there and then import that into the garden. This is not the first time I've Googled this, but maybe I haven't thought about it in this space. I've been having so much good luck setting up little Rust projects that maybe this is finally the case.
	- ## Prior art
		- [[Key/Remapper/Report/26/12/Cross-Platform-Keyboard-Remapping-Prior-Art-and-the-Case-for-a-New-Rust-Binary]] surveys the existing tools. [[kanata]] already remaps keys from one config on Linux, macOS and Windows, in Rust, and [[keymapper]] already shares one config file across operating systems with per-host branches. What a new binary would add is the dotfiles side: one portable config with host overlays, a command that explains missing permissions on each OS, and tested Caps Lock presets for Vim and tmux. The report suggests starting with a chezmoi setup around kanata.
		- WSL gets its keys from Windows, so the Windows mapping covers it.
		- Linux: [[keyd]], [[xremap]], [[evremap]], [[Interception-Tools]], [[input-remapper]], [[Hawck]]. macOS: [[Karabiner-Elements]], [[Hammerspoon]]. Windows: [[AutoHotkey]], [[PowerToys]], [[Interception]]. All three: [[kanata]], [[keymapper]], [[KMonad]], [[espanso]].
