logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-21 05:47 EST
asked-by:: `escaps-proposal` in [[Claude Code]]
date:: [[2026-12-21 Mon]]

- # Should I install ESCAPS's kernel-level Caps Lock mapping on Omarchy, and does "no program runs" meet my formal-verification requirement?
	- ## Why it's mine
		- `escaps-proposal`, a Claude Code worker under `encode-manager`, asks. It wrote the [[ESCAPS]] proposal I requested on [[Rust/Idea/26/12/My-Own-Cross-Platform-Key-Remapper]] and left these two questions under `## Open Questions` in [propose-escaps design.md](https://github.com/codekiln/escaps/blob/main/openspec/changes/propose-escaps/design.md).
		- The first changes what a key under my fingers does and needs my `sudo` password. The second sets aside a requirement I stated in my own words, "as long as it's got formal verification", and only I can say whether what replaces it is what I meant.
	- ## Situation
		- I asked for ESCAPS: [[Key/Caps-Lock]] sends [[Key/Escape]] and nothing else, on [[Omarchy]] and macOS, with security first, formal verification and as few dependencies as possible.
		- Today on Omarchy my dotfiles map the key with an [[XKB]] option, `dotfiles:caps_escape_shift_compose`. It works inside [[Hyprland]] only, a held key sends one Escape, and [[⇧]] + Caps Lock stays Omarchy's [[Key/Compose]] key. macOS has no mapping yet.
		- The worker read eleven remappers at their source for [[ESCAPS/Report/26/12/How-Existing-Key-Remappers-Are-Built]]. Each keeps a privileged program running that reads every key, and none claims formal verification.
		- The proposal is that ESCAPS runs no program. On Omarchy it is a six-line [[udev]] hardware database file that makes the Linux kernel report Escape for the Caps Lock key. On macOS it is a launch agent that runs Apple's [[hidutil]] once at login. The repository's tests compile the Linux file without root and check that it reaches my Keychron K2 and no mouse.
	- ## Complication
		- Once the kernel reports Escape, nothing above it can tell the key was Caps Lock. XKB can no longer bind [[⇧]] + Caps Lock by name, so Compose stops working there unless it moves.
		- I asked for formal verification, and this design has none, because formal verification proves things about a program and ESCAPS has no program where keys pass.
		- The mapping has never run on a live keyboard. Installing it needs root, which the worker doesn't use. The macOS file has never run on a Mac.
	- ## Question
		- **Compose:** when Caps Lock is Escape in the kernel on Omarchy, where does Compose go, or do I keep today's XKB option and leave ESCAPS off Omarchy?
		- **Proof:** do I accept "no ESCAPS code runs, so there is nothing to prove" in place of formal verification?
	- ## Recommendation
		- **Compose: move it to [[⇧]] + Escape.** My fingers do what they do today, [[⇧]] + Caps Lock, and Compose starts; [[⇧]] + the real Escape key starts it too. I get Escape from Caps Lock in the login greeter and the text consoles as well, and a held key repeats. The worker compiled such an option with `xkbcli compile-keymap` 1.13.2, which printed `key <ESC> { type= "TWO_LEVEL", symbols[1]= [ Escape, Multi_key ] }`.
		- **Proof: accept.** A proved daemon would be a root program that reads every key, and its proof would stop at the kernel calls around it. Six lines of data that I can read are easier to trust than that.
		- ### What saying yes runs
			- Saying `yes` means these three commands run on this Omarchy machine, from `~/ghq/github.com/codekiln/escaps`, in the worker's pane or my own terminal. All three need root, and `sudo` asks for my password once.
			- ~~~sh
			  sudo install -Dm644 linux/90-escaps.hwdb /etc/udev/hwdb.d/90-escaps.hwdb
			  sudo systemd-hwdb update
			  sudo udevadm trigger --subsystem-match=input --action=change
			  ~~~
			- `install` copies the six-line file [linux/90-escaps.hwdb](https://github.com/codekiln/escaps/blob/main/linux/90-escaps.hwdb) into `/etc/udev/hwdb.d/`. Nothing changes yet.
			- `systemd-hwdb update` rebuilds `/etc/udev/hwdb.bin`, the compiled database udev reads, from every file in `/usr/lib/udev/hwdb.d` and `/etc/udev/hwdb.d`.
			- `udevadm trigger` makes udev look at each input device again. For each keyboard it changes one entry in the kernel's table: Caps Lock now reports Escape. From that moment [[⇧]] + Caps Lock is [[⇧]] + Escape, and Compose is gone from that key until [codekiln/dotfiles#861](https://github.com/codekiln/dotfiles/issues/861) moves it.
			- Then the worker runs `bin/escaps-check`, and I press and hold Caps Lock in Insert mode in [[LazyVim]].
			- To undo it, run these two commands, then unplug and replug the keyboard or reboot. The kernel keeps a keyboard's table until the keyboard goes away.
			- ~~~sh
			  sudo rm /etc/udev/hwdb.d/90-escaps.hwdb
			  sudo systemd-hwdb update
			  ~~~
			- macOS is not part of this yes. It needs no root: a launch agent copied to `~/Library/LaunchAgents`, which the dotfiles would do.
	- ## Options
		- ### Compose
			- **Move Compose to [[⇧]] + Escape, and install ESCAPS (recommended).** Caps Lock is Escape everywhere the kernel delivers keys, and a held key repeats. Compose keeps its finger movement. A program that binds [[⇧]] + Escape would stop receiving it; none of mine is known to. Between the install and the dotfiles change, Compose is missing. Reply `yes`.
			- **Move Compose to another key, and install ESCAPS.** The same kernel-level key. Compose goes to a key such as Right Alt with the stock option `compose:ralt`, and I relearn where it is. Reply `ralt`.
			- **Keep today's XKB option, and leave ESCAPS off Omarchy.** Nothing changes: no root, Compose stays, Caps Lock is Escape inside Hyprland only, and a held key sends one Escape unless `repeat = Yes` is added to the option. ESCAPS would ship for macOS only. Reply `xkb`.
		- ### Proof
			- **Accept "nothing runs, so nothing to prove" (recommended).** ESCAPS stays as designed: no new code can read a key, and tests fail if either mapping file grows. Covered by `yes`, `ralt` and `xkb`.
			- **Ask for a verified program anyway.** ESCAPS becomes a small C daemon proved with [[Frama-C]] that grabs each keyboard and retypes keys. I get a machine-checked proof of its logic. I also get a root daemon that reads every key, more code to keep working as the kernel changes, and a proof that doesn't cover the kernel calls around it. Reply `prove`, alone or after another word, as in `xkb prove`.
	- ## Evidence
		- The design, with the comparison table and the threat model: [propose-escaps design.md](https://github.com/codekiln/escaps/blob/main/openspec/changes/propose-escaps/design.md).
		- The whole Linux mapping, [linux/90-escaps.hwdb](https://github.com/codekiln/escaps/blob/main/linux/90-escaps.hwdb), comments aside, as its two records:
			- ~~~text
			  evdev:input:b0003*,14,k*
			  evdev:input:b0005*,14,k*
			  evdev:input:b0018*,14,k*
			   KEYBOARD_KEY_70039=esc
			  ~~~
			- ~~~text
			  evdev:atkbd:*
			   KEYBOARD_KEY_3a=esc
			  ~~~
		- The install and undo commands as the repository documents them: [docs/installation.md](https://github.com/codekiln/escaps/blob/main/docs/installation.md).
		- The survey: [[ESCAPS/Report/26/12/How-Existing-Key-Remappers-Are-Built]]. kanata locks 279 Rust packages; keyd has a config parser, a socket and a shell-command action.
		- Wiring into the dotfiles, which waits on this decision: [codekiln/dotfiles#861 Wire ESCAPS into the Omarchy privileged install and the macOS setup](https://github.com/codekiln/dotfiles/issues/861).
		- What isn't tested:
			- The Linux mapping on a live keyboard. The file's matching is tested; the kernel call runs for the first time when I say yes.
			- Holding a real key in LazyVim. The worker fed forty Escapes to headless Neovim 0.13.0 with LazyVim 16.0.3: it stayed in Normal mode with the text intact.
			- Anything on macOS. Apple's [Technical Note TN2450](https://developer.apple.com/library/archive/technotes/tn2450/_index.html) says: "Key remappings are lost when the system is restarted or if the keyboard service is removed (for example when the last keyboard is disconnected.)" The launch agent covers the restart. A Mac whose only keyboard is external or Bluetooth could lose the mapping at a reconnect until the next login.
		- What Caps Lock does on Omarchy today, and what each mapping breaks: [[LazyVim/Q/How-Do-I-Map-Caps-Lock-to-Escape-Across-Platforms]].
	- ## My Decision
		- **Choice:**
		- **Reason:**
	- ## Outcome
		-
