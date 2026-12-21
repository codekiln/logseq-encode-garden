logseq-entity:: [[Logseq/Entity/ChatGPT/Deep-Research/Report]]
cgpt-link:: https://chatgpt.com/c/6b27f7a8-bd50-83e9-9853-1f2eca44e12a
date-created:: [[2026-12-20 Sun]]
see-also:: [[Rust/Idea/26/12/My-Own-Cross-Platform-Key-Remapper]], [[kanata]], [[keymapper]], [[Key/Escape]], [[ESCAPS]], [[ESCAPS/Report/26/12/How-Existing-Key-Remappers-Are-Built]]

- # Cross-Platform, Config-File-Driven Keyboard Remapping: Prior Art and the Case for a New Rust Binary
	- ## Summary
		- Two existing tools already do most of what the idea asks for. [[kanata]] is a Rust remapper for Linux, macOS and Windows with tap-hold keys, layers, macros and live reload. [[keymapper]] is a C++ remapper built to share one config file across Linux, Windows, macOS and FreeBSD, with per-OS and per-host branches inside that file.
		- Every serious remapper needs a privileged, OS-specific piece: evdev and uinput access on Linux, the Karabiner DriverKit virtual keyboard on macOS, and keyboard hooks or the Interception driver on Windows. A single binary with no setup can't reach that level on all three systems.
		- Caps Lock as Escape on tap and Control on hold is already solved by kanata, [[keyd]], [[xremap]], [[KMonad]], [[evremap]] and caps2esc.
		- A new Rust binary earns its place as a dotfiles-native layer: one portable config, chezmoi-friendly host overlays, a `doctor` command that explains missing permissions, and tested Escape/Control presets for Vim and terminal users. The report recommends prototyping that around kanata first, and checking keymapper before writing anything.
		- WSL takes its keyboard input from the Windows host, so the Windows mapping covers WSL.
	- ## Executive assessment
		- By December 2026 the idea has two close precedents: [[kanata]] and houmain/[[keymapper]].
		- kanata is the strongest match for a cross-platform remapping engine: tap-hold, layers, macros, a text config, Linux, macOS and Windows support, live reload, and a [[Rust]] implementation. Its repository has about 8.2k GitHub stars and active 2026 development, including substantial macOS and Windows backend work. [^1]
		- keymapper matches the dotfiles half of the brief even more closely. Its stated goals include sharing one configuration among GNU/Linux, Windows, macOS and FreeBSD. It searches XDG-style config locations on every platform, reloads when the file changes, and supports `[system = "Linux"]` and `[system = "Windows"]` conditionals, environment-variable expressions, per-device and per-application contexts, macros and multiple processing stages. For this use case its drawbacks are that it is written in C++ and has a smaller community, about 1.2k stars. [^2]
		- Low-level, system-wide remapping on all three desktop systems needs a privileged, platform-specific component. On Linux the usual design reads from evdev and writes through uinput, which needs access to `/dev/input` and `/dev/uinput`. On current macOS the strongest tools use a DriverKit virtual HID device and privileged input capture. On Windows, hook and `SendInput` designs are limited by UIPI and elevated applications, while the Interception driver needs an administrator to install a kernel driver. [^3]
		- For the motivating case, Caps Lock to Escape or Caps tap to Escape and hold to Control, a new remapping engine would duplicate mature tools. kanata, keyd, xremap, KMonad, evremap and caps2esc already do exactly that. keyd's quickstart uses `capslock = overload(control, esc)`, KMonad documents Caps as tap-Escape and hold-Control, and evremap was written partly to solve that problem. [^4]
		- The strongest case for a new project is a dotfiles-native orchestration layer: one portable config, automatic platform adaptation, first-class [[chezmoi]] integration, safe tap-hold presets for terminal and Vim users, install and permission diagnostics, and one interface over the OS-specific input backends. Even then, reusing or contributing to kanata's engine is likely the better engineering path.
	- ## Where these tools sit in the input stack
		- Where a tool intercepts input matters more than its config syntax. The lower a remapper sits, the less the terminal, compositor, editor or [[tmux]] can tell that a key was remapped.
		- ### Linux
			- The modern low-level path is physical HID → kernel input → evdev → remapper → uinput virtual keyboard → libinput, compositor, X or TTY → application.
			- [[keyd]] describes itself as an evdev and uinput daemon. [[xremap]] also uses evdev and uinput. [[evremap]] grabs one input device exclusively, tracks keyboard state and emits through a virtual device. [[Interception-Tools]] builds pipelines on evdev, libevdev and uinput. Because all of this happens below X11 and [[Wayland]], these tools work with either display protocol and in Linux virtual consoles too. [^4]
			- This suits Wayland well. Wayland removed the global-input hooks X11 offered, and a program reading kernel input devices needs no permission from Wayland. Application-aware mappings are the exception: knowing which window has focus depends on the compositor. xremap ships compositor-specific integrations, including a [[Hyprland]] build. keymapper gets focus directly from wlroots compositors and needs extra components for GNOME and KWin. [^6]
		- ### macOS
			- macOS tools fall into two groups. [[Hammerspoon]] works at the Quartz event-tap level: `hs.eventtap` can observe, suppress and synthesize keyboard events, needs Accessibility permission, and stops intercepting while Secure Input is on. [^7]
			- [[Karabiner-Elements]] goes lower. Its root `Karabiner-Core-Service` seizes the configured keyboards, transforms their events, and forwards them through a separate privileged daemon to a DriverKit virtual HID device, which macOS sees as a hardware keyboard and mouse. [^8]
			- kanata, KMonad and keymapper all reuse Karabiner's virtual HID infrastructure on modern macOS. kanata's macOS setup grabs keyboards through Karabiner-DriverKit-VirtualHIDDevice, KMonad's install docs describe the same dependency, and keymapper depends on the same driver. [^9] The mature projects share pqrs.org's virtual HID driver and leave the signed macOS driver to Karabiner, which sets a precedent for a new Rust binary.
		- ### Windows
			- User-mode remappers usually install a global low-level keyboard hook, `WH_KEYBOARD_LL`, to observe and suppress keys, and send replacements with `SendInput`. Microsoft documents that the hook is called back on the installing thread and that Windows silently removes a hook that processes too slowly. `SendInput` is subject to User Interface Privilege Isolation, so a process normally can't inject keys into a higher-integrity process. [^10]
			- kanata's default `winIOv2` backend uses a hook plus `SendInput`. Its `wintercept` build uses the lower-level [[Interception]] driver, which works in more applications. [^11]
			- An administrator installs the Interception driver from an elevated console, and software built on it sees input below the user-mode hook layer. [^12] It brings more friction and risk: kanata and keymapper both warn of an Interception bug where devices stop working after repeated disconnects until a reboot. [^11]
	- ## Survey of the major projects
		- ### kanata
			- [[kanata]] is the strongest existing answer to the question. It is a Rust remapper for Linux, macOS and Windows with layers, tap-hold actions, macros, Unicode, leader-style sequences, live reload and an optional TCP control interface. Its config is an S-expression `.kbd` file. [^14]
			- On Linux it reads kernel input and writes through uinput. The recommended non-root setup puts the user in the `input` and `uinput` groups, loads the `uinput` module, and can run kanata as a user systemd service. [^3]
			- On macOS it needs the Karabiner DriverKit virtual HID driver, root access to that driver's root-only IPC endpoint, approval of the DriverKit extension, and Input Monitoring permission. A sample LaunchDaemon runs kanata as root at boot. [^9]
			- On Windows the default backend is a low-level hook plus `SendInput`, and the optional Interception build works lower in the stack. The hook build can't reach privileged windows and some VM inputs unless kanata runs elevated or with UIAccess. The Interception build avoids more of those limits and needs the driver. [^11]
			- It fits a dotfiles repo well. The config is plain text, with includes, platform-specific sections, multiple configs and live reload. Device-selection settings, such as Linux device paths or macOS device-name lists, need a restart to change. [^17] Its releases and issue tracker show work through December 2026, including new tap-hold behavior and macOS fixes. [^18]
		- ### keymapper
			- [[keymapper]] deserves more attention than it usually gets. It calls itself a cross-platform, context-aware remapper meant to share configuration among Linux, Windows, macOS and FreeBSD. Its config language is concise, such as `CapsLock >> Backspace`, and it looks in `$XDG_CONFIG_HOME`, `~/.config`, system paths, and Windows profile and AppData paths. `-u` watches the config and reloads it on change. [^2]
			- Context blocks can branch on operating system, process, window title, window class, device, device ID, and environment variables such as the hostname. It supports aliases, macros, abstract commands and multiple processing stages. [^2] A chezmoi repo could hold one config file with local branches in it.
			- It splits `keymapperd`, which holds the input and injection privileges, from the user-level process that applies the mapping. On Linux it installs a daemon and reads Wayland focus. On macOS it depends on the Karabiner DriverKit package and installs launchd components. On Windows it uses hooks, recommends elevating the daemon so Windows-key and elevated-app mappings work, and can use Interception where it must filter by device. [^21]
			- Compared with kanata it has a smaller community, a different language and different semantics. It buffers keys until it knows which expression applies, and its docs explain the partial-match and longest-match rules. For Vim-heavy use, test latency wherever one mapping is a prefix of another. [^2]
		- ### Linux remappers
			- [[keyd]] is the best Linux-only answer for Caps Lock. It is a small C daemon on kernel input that works in X11, Wayland and TTYs, supports layers and key overloading, and its quickstart shows Caps tap → Escape and hold → Control. Config lives under `/etc/keyd`, and `sudo keyd reload` rereads it without restarting the daemon. [^4] It has about 6.2k GitHub stars. [^24] It runs only on Linux.
			- [[xremap]] is a Rust remapper on evdev and uinput for X11 and Wayland. It supports app-specific and device-specific mappings, sequences, virtual modifiers, tap-hold, commands, remote control, and watching devices and config files. Config is YAML or JSON, and several files can be merged from the command line. [^25] It released in September 2026 and ships desktop-specific builds including Hyprland, which makes it a strong fit for an [[Omarchy]] machine. [^6] Its repository has about 2.2k stars and several maintainers. [^25] It targets Linux and FreeBSD.
			- [[evremap]], also Rust, is narrower. It grabs one evdev device exclusively and emits through a virtual device, and its README says the result works in Wayland, X11 and the console. It uses TOML and runs as root or with evdev and uinput permissions under systemd. [^28] It was written partly for Caps tap-Escape and hold-Control. Development is quieter than kanata or xremap: open issues still ask for releases, richer dual-role keys, app-specific mappings and multi-device combinations. [^29]
			- [[Interception-Tools]] with caps2esc does the same thing as a Unix pipeline. `udevmon` launches a pipeline such as `intercept -g DEVICE | caps2esc | uinput -d DEVICE`. caps2esc offers several Caps-as-Escape and Control modes, and other plugins add dual-function keys. [^30] It shows how composable the design can be, and it runs only on Linux.
			- [[input-remapper]] is a Linux Python and GTK tool that also injects at the kernel input level and works on X11 and Wayland. It centers on a GUI, stores valid JSON files in the user's config directory, and runs a daemon that loads presets automatically. [^31] It has about 6.1k stars and released 2.2.1 in 2026. [^32] For a terminal-centered dotfiles setup, its device and preset model fits less neatly than keyd, xremap or kanata.
			- [[input-remapper-rs]] is a newer Rust rewrite for Linux input devices. It advertises evdev and uinput remapping, compatibility with input-remapper preset files, a TUI, a systemd daemon and a small static binary. [^33] It runs only on Linux.
			- [[Hawck]] splits a privileged input daemon, which grabs devices exclusively and drives a virtual keyboard, from a user-level macro daemon that evaluates [[Lua]] rules. It works at the Linux input level across Wayland, X11 and TTYs and reloads scripts automatically. Its security model requires each newly referenced key to be whitelisted. [^34] It shows that keeping the config evaluator unprivileged is cleaner.
		- ### KMonad
			- [[KMonad]] is the older cross-platform reference design. Written in [[Haskell]], it supports Linux, Windows and macOS with layers, multi-tap, tap-hold and multi-use buttons, macros and command buttons. Its config is an S-expression language close to kanata's. [^35]
			- Its per-platform design foreshadows kanata's: uinput on Linux, a low-level keyboard hook and an event-send sink on Windows, and IOKit for input with Karabiner's virtual HID extension for output on macOS. [^36] Linux users need input and uinput permissions. macOS users install the Karabiner extension, start its daemon, run KMonad with enough privilege, and grant input permissions. [^37]
			- Version 0.4.5 came out on May 3, 2026 with an updated Karabiner DriverKit dependency, and the repository has about 5.1k stars. [^38] The project warns that its maintainer is sometimes unavailable for health reasons. [^39]
		- ### Platform-native tools
			- [[Karabiner-Elements]] is the benchmark for macOS remapping. Its root core service takes exclusive access to the configured keyboards and sends transformed events to a privileged virtual HID daemon, which drives a DriverKit virtual keyboard and mouse. [^8] Installing it means approving a system extension, installing privileged background components, and granting Accessibility and Input Monitoring permissions. [^41]
			- Its config is plain JSON under `~/.config/karabiner`, which a dotfiles repo can hold. Complex modifications are verbose, and edits made in the UI rewrite the file and drop comments. [^42] It is the macOS foundation to reuse.
			- [[AutoHotkey]] is the Windows automation incumbent. Its remaps and hotkeys can use Windows keyboard hooks, and its `SendInput` machinery synthesizes the replacement events. [^43] An `.ahk` file is good source-controlled config, and the language supports arbitrary logic. It runs only on Windows, and UAC matters: by default a script running without elevation can't automate an elevated program, so AutoHotkey offers a UIAccess mode. [^44] It has 13.7k stars and repository activity as recently as December 19, 2026. [^45]
			- [[PowerToys]] Keyboard Manager installs easily and suits basic remaps set in a GUI. It uses keyboard hooks, works only while PowerToys runs, has no effect on the login screen, and reaches elevated applications only when PowerToys itself runs elevated. Microsoft also documents hook conflicts, frame-rate drops in games, and modifier and AltGr edge cases. [^46] PowerToys has about 142k GitHub stars, and Keyboard Manager is a GUI preference tool with a weak dotfiles story. [^47]
			- [[Hammerspoon]] is the macOS counterpart to AutoHotkey for automation. Its Lua config suits source control and app-aware behavior, and its keyboard features use macOS event taps. Event taps need Accessibility permission and stop working while Secure Input is on. [^7] The project has about 16.4k stars. [^49]
			- [[Interception]] for Windows is infrastructure for remappers to build on. Installing it takes an administrator command prompt and deploys a keyboard and mouse driver. [^12] The repository has about 2.1k stars. Its 2026 issues ask about Windows 11 installation, Secure Boot, ARM64, anti-cheat blocking, licensing and an absent maintainer, so a new product should treat it as risky as a default. [^51] It still works as an optional deep Windows backend where hooks fall short.
		- ### Text expanders and similar tools
			- [[espanso]] shows the product shape more than it solves the same problem. It is a Rust app for Windows, macOS and Linux with YAML config files, app-specific rules, scripts, regex triggers, packages and documented Git syncing of its config. It has about 15k stars. [^52]
			- Its Wayland support is documented as experimental, with compositor-specific limits, and some keyboard hotplugs need a restart. [^54] espanso watches typed sequences and replaces text. That suits snippets and leaves out modifier behavior, Caps tap-hold, games, raw terminal keys and remapping before input reaches the application.
			- [[AutoKey]] offers hotkeys, snippets and Python automation on Linux; its stable design centers on X11, and Wayland support is still in progress. [^55] [[Beeftext]] is a Windows snippet manager in maintenance mode since 2023. [^56] Taurine is a newer Rust project aimed at espanso-style cross-platform text expansion. [^57] These offer UX and config ideas, and each still needs a keyboard remapping backend beneath it.
	- ## Comparison
		- Each project's platforms, place in the input stack, privileges, config, tap-hold support, Wayland support, reload, terminal fit and state.
		- ### [[kanata]]
			- Linux, macOS and Windows. Linux evdev and uinput; macOS Karabiner DriverKit HID; Windows low-level hook with `SendInput`, or Interception.
			- Linux device permissions; macOS root, driver approval and Input Monitoring; Windows optional elevation or driver.
			- Plain `.kbd` with includes and platform sections. Excellent tap-hold. Works on Wayland at the evdev layer. Live reload. Excellent in terminals and tmux.
			- Very active, about 8.2k stars. [^14]
		- ### [[keymapper]]
			- Linux, macOS, Windows and FreeBSD. A privileged daemon on low-level Linux devices, Karabiner virtual HID on macOS, hooks or optional Interception on Windows.
			- Platform friction similar to kanata.
			- One text config with OS, environment, app and device conditionals. Capable sequence and state model. Low-level mapping works on Wayland; app context depends on the compositor. Reloads on file change. Excellent in terminals; test prefix buffering.
			- Active, about 1.2k stars. [^2]
		- ### [[KMonad]]
			- Linux, macOS and Windows. uinput, a low-level hook, and IOKit with Karabiner.
			- Similar to kanata, with a more involved macOS setup.
			- Plain `.kbd` language. Excellent tap-hold. Works on Wayland on Linux. Reload is less polished than kanata's. Excellent in terminals.
			- Active, 0.4.5 in May 2026, about 5.1k stars. [^36]
		- ### [[keyd]]
			- Linux. evdev and uinput daemon.
			- Root systemd install or device permissions.
			- Small INI-like files in `/etc/keyd` and a reload command. Excellent tap-hold. Works on Wayland. Excellent in terminals.
			- Mature, about 6.2k stars. [^4]
		- ### [[xremap]]
			- Linux and FreeBSD. evdev and uinput.
			- Root or udev device permissions.
			- YAML, several files, watch mode with `--watch`. Tap-hold supported. Excellent on Wayland, including Hyprland. Excellent in terminals.
			- Active, September 2026 release, about 2.2k stars. [^25]
		- ### [[evremap]]
			- Linux. Exclusive evdev grab and a virtual uinput device.
			- Root or input and uinput permissions; systemd.
			- TOML. Tap-hold is its core use case. Works on Wayland. Reload by restarting the service. Excellent in terminals.
			- Smaller and slower-moving. [^28]
		- ### [[Interception-Tools]] and caps2esc
			- Linux. libevdev pipeline into uinput.
			- Privileged input access; a `udevmon` service.
			- YAML orchestration and pipeline arguments. Specialized tap-hold support. Works on Wayland. Reload through the service. Excellent in terminals.
			- Stable niche tooling. [^30]
		- ### [[input-remapper]]
			- Linux. evdev and uinput daemon.
			- System service; packaged install.
			- JSON presets made in a GUI. Macros and triggers. Works on Wayland. Daemon autoloads presets. Good in terminals.
			- Active, about 6.1k stars. [^31]
		- ### [[Karabiner-Elements]]
			- macOS. Exclusive HID grab → privileged daemon → DriverKit virtual HID.
			- High friction: system extension, privileged daemons, Accessibility and Input Monitoring permissions.
			- JSON that source control can hold, verbose and rewritten by the UI. Excellent tap-hold. Handles config changes at runtime. Excellent in terminals.
			- The dominant mature macOS tool. [^8]
		- ### [[AutoHotkey]]
			- Windows. Hotkey and low-level hooks with synthesized input.
			- Low friction; UIAccess or elevation for elevated targets.
			- Excellent scripting. Tap-hold by script. Script reload. Very good in terminals, with hook caveats.
			- Active, about 13.7k stars. [^44]
		- ### [[PowerToys]] Keyboard Manager
			- Windows. Keyboard hooks.
			- Easy install; an elevation mismatch affects admin apps.
			- GUI settings with a weak dotfiles story. Limited tap-hold. Applied from the GUI. Fine for basic remaps.
			- Very active as part of PowerToys. [^46]
		- ### [[Hammerspoon]]
			- macOS. Event-tap interception and synthesis.
			- Accessibility permission; limited by Secure Input.
			- Excellent Lua dotfiles. Tap-hold by script, awkwardly. Lua reload. Good in terminals within the event-tap limits.
			- Mature, about 16.4k stars. [^7]
		- ### [[espanso]]
			- Linux, macOS and Windows. Detects and replaces typed text.
			- Platform accessibility and input requirements.
			- Excellent YAML and Git story. No tap-hold. Experimental on Wayland. Config-driven. Great for text and absent for modifier behavior.
			- Mature, about 15k stars. [^68]
		- The pattern: tap-hold, layers, chords, sequences, macros and config reload are solved many times over. The hard part is keeping three reliable input and output backends working as each OS changes its security model.
	- ## Terminals, tmux, SSH, WSL and tap-hold
		- Low-level remappers suit terminal work. When Caps becomes Escape before the compositor or terminal sees it, the terminal receives Escape, and tmux and [[nvim]] can't tell Caps was the source. When Caps is held as Control, the terminal produces the same control sequences as a physical Control key, because the remapper emits a virtual keyboard event ahead of the application's input handling. [^28]
		- The same holds over SSH. A local low-level remapper acts before the terminal produces the bytes SSH sends, so the remote host sees the result. This follows from where these tools sit; it is an inference, and kanata, keyd and xremap don't document SSH behavior specifically. [^4]
		- ### WSL
			- Treat WSL as part of the Windows platform. In command-line WSL sessions, the Windows terminal receives Windows keyboard input and WSL programs read what arrives on their TTY; Microsoft has described WSL processes as consuming input through the TTY with no knowledge of the physical keyboard. [^71] For WSLg GUI apps, Microsoft runs the Linux desktop in Weston and sends it to a Windows client over RDP, so keyboard and mouse input crosses that client-server boundary. [^72]
			- So install the WSL remap on Windows. A Windows-side kanata, keymapper or AutoHotkey mapping changes keys in Windows Terminal before the WSL process sees the terminal bytes, and it sits on the same Windows-side input path that feeds WSLg. An evdev remapper inside WSL has no physical keyboard to grab.
		- ### Tap-hold and Vim
			- Tap-hold raises the one Vim-specific issue: the remapper can't send Escape until it decides Caps was a tap and the start of no hold or chord. Every dual-role design has a timing policy. keyd calls it overloading, KMonad exposes multi-use timing, and kanata offers several tap-hold actions, adding options such as requiring prior idle time by 2026. [^4]
			- For a Vim-heavy workflow, this matters more than raw engine latency. The evdev and uinput loop can run in well under a millisecond, and keyd aims far below 1 ms, yet a 150 to 250 ms dual-role window can make Escape feel slow. [^4] A good implementation tells apart tap-on-release, hold-when-another-key-is-pressed, timeout and prior-idle, and acts on whichever happens first. kanata and KMonad do this much better than simple hook scripts.
			- Key repeat belongs in the remapper's state machine. KMonad's Windows implementation handles autorepeat explicitly, and low-level Linux tools receive native press, repeat and release events from evdev. [^75]
	- ## Which existing tool comes closest
		- For one mature engine and one keymap language across Linux, macOS and Windows, [[kanata]] comes closest: Rust, active maintenance, strong dual-role behavior, platform support, live reload, a sizable community and low-level backends. [^1]
		- For one dotfiles file with platform and host conditionals that reloads when edited, [[keymapper]] may be closer today. Its docs advertise sharing one config across operating systems, its context blocks cover system, app, device and environment, it branches on `$HOSTNAME` natively, and it watches its config file. [^2]
		- ### kanata's gaps for this use case
			- On macOS it still needs the Karabiner DriverKit driver, root operation and IPC access, system-extension approval and Input Monitoring; the kanata executable alone can't remap. [^9]
			- On Windows it offers two imperfect options: hooks with `SendInput`, which can't reach higher-integrity windows, or Interception, which needs a driver and has known stability problems. [^11]
			- Some device-selection settings need a restart to change. [^17]
			- It ships an engine, a config language, binaries and sample service files. A guided "set this machine up from my dotfiles and explain every missing permission or backend" experience is still missing, and its README covers background startup separately for each platform. [^14]
			- Its config language describes keyboard programming in its own syntax. chezmoi users would find a TOML or YAML schema easier to template, validate, generate and edit with standard tools. This is a judgment about ergonomics; the language itself can express everything needed.
		- ### keymapper's gaps
			- It is written in C++, its community is smaller, its deep Windows backend inherits Interception's problems, and its macOS support inherits Karabiner DriverKit. Its sequence buffering means latency-sensitive mappings must keep common keys from waiting while the engine resolves a longer sequence. [^2]
	- ## What a new Rust binary could add
		- A new Rust project is compelling when its product is config portability and platform lifecycle; the key transformation itself is solved.
		- The strongest differentiator would be a stable semantic model independent of any backend, such as:
			- ```toml
			  [remap]
			  caps_lock = "escape"
			  
			  [dual_role.caps_lock]
			  tap = "escape"
			  hold = "left_control"
			  hold_on_other_key = true
			  timeout_ms = 180
			  
			  [platform.macos]
			  backend = "karabiner-virtual-hid"
			  
			  [platform.windows]
			  backend = "hook"
			  elevated_backend = "uiaccess"
			  
			  [platform.linux]
			  backend = "evdev-uinput"
			  
			  [host.work-mac]
			  exclude_devices = ["Apple Internal Keyboard / Trackpad"]
			  ```
		- The binary would compile that config into an internal key-state graph and pick a platform backend. keymapper already supports OS and environment conditionals and kanata already provides one cross-platform engine, and neither presents itself as infrastructure-as-code for the keyboard. [^2]
		- ### Explicit capability checks
			- A `remap doctor` command could report: on Linux, `/dev/input` readable, `/dev/uinput` writable, virtual device created; on macOS, DriverKit extension version compatible, daemon reachable, Input Monitoring approved; on Windows, current integrity level, UIAccess status, hook working, Interception absent. The friction is real and unavoidable, and kanata's per-platform setup docs and Karabiner's multi-process permission model show that nobody presents it coherently yet. [^3]
		- ### Privilege separation from the start
			- [[Hawck]] and keymapper show the value of a small privileged input daemon paired with a less-privileged config process. [^84] A Rust implementation could keep the privileged part tiny, auditable and unable to run shell commands, while the unprivileged part parses the config, watches chezmoi-managed files, reports diagnostics and talks to it over a narrow authenticated IPC protocol.
		- ### Dual-role presets for terminal and Vim users
			- Presets could encode: send Escape at once when Caps is released before any other key; become Control as soon as another key is pressed; use prior-idle heuristics to avoid accidental holds; keep native autorepeat; leave terminal modifier state alone. kanata already has most of the primitives, including increasingly fine tap-hold controls. [^1] The new value would be tested policy and predictable behavior across operating systems.
		- ### Dotfiles-native composition
			- XDG config wherever possible, `include`, `$HOME` and environment expansion, deterministic per-host overlays, schema versioning and migration, `check`, `fmt` and `test` subcommands, a simulator for CI, and perhaps `remap resolve --host … --platform …` to print the effective mapping. kanata already validates and simulates configs and reloads live; keymapper already has environment conditions and hot reload. [^14] Combining these into a Git- and chezmoi-oriented UX would be incremental and useful.
		- ### A Windows backend fallback policy
			- Default to `WH_KEYBOARD_LL` and `SendInput`, detect integrity boundaries, offer a signed UIAccess build for elevated applications, and keep driver-level input as an explicit option. Microsoft documents UIAccess as the mechanism that lets accessibility software read input across integrity levels and drive applications through `SendInput`. [^87] That beats requiring an aging third-party kernel driver.
		- ### Limits any new project inherits
			- Linux kernel input permissions, macOS TCC and DriverKit, and Windows UIPI are OS security boundaries, so every remapper needs some privileged setup. [^3] WSL input comes from the Windows host, so the Windows mapping should cover WSL automatically. [^72]
		- ### Recommendation
			- Start with the chezmoi experience around kanata: keep a canonical or generated kanata config in the dotfiles repo, package platform startup and permission setup, define a tuned Caps, Escape and Control policy, and document that WSL inherits the Windows mapping. kanata already provides the cross-platform state machine, a Rust implementation, a low-level Linux backend, a Karabiner-backed macOS path, two Windows paths, config validation, live reload and a sizable active community. [^1]
			- If that prototype hits real limits in the config language, contribute host and environment overlays, better service and bootstrap tooling, permission diagnostics, or a declarative frontend to kanata, which keeps one community. Before writing anything, evaluate keymapper, whose single cross-platform conditional config already covers much of the dotfiles vision. [^2]
			- A standalone Rust project is justified by a larger goal: chezmoi for keyboard behavior, with one portable config, one CLI, one diagnostic model, one tested set of terminal-safe behaviors, and the unavoidable OS-specific input backends behind it. In that plan kanata is the strongest prior art and possibly the engine to build on.
	- ## Footnotes
		- [^1]: https://github.com/jtroo/kanata
		- [^2]: https://github.com/houmain/keymapper
		- [^3]: https://github.com/jtroo/kanata/blob/main/docs/setup-linux.md?utm_source=chatgpt.com
		- [^4]: https://github.com/rvaiya/keyd/blob/master/README.md?plain=1&utm_source=chatgpt.com
		- [^6]: https://github.com/xremap/xremap/releases?utm_source=chatgpt.com
		- [^7]: https://www.hammerspoon.org/docs/hs.eventtap.html?utm_source=chatgpt.com
		- [^8]: https://karabiner-elements.pqrs.org/docs/help/advanced-topics/security/?utm_source=chatgpt.com
		- [^9]: https://github.com/jtroo/kanata/blob/main/docs/setup-macos.md?utm_source=chatgpt.com
		- [^10]: https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setwindowshookexa?utm_source=chatgpt.com
		- [^11]: https://github.com/jtroo/kanata/releases?aliasId=5guFFrcxhm3pdlWxu%3FisPin%3Dfalse&utm_source=chatgpt.com
		- [^12]: https://github.com/oblitum/Interception/blob/master/README.md?plain=1&utm_source=chatgpt.com
		- [^14]: https://github.com/jtroo/kanata/blob/main/README.md?plain=1&utm_source=chatgpt.com
		- [^17]: https://github.com/jtroo/kanata/blob/main/cfg_samples/kanata.kbd?utm_source=chatgpt.com
		- [^18]: https://github.com/jtroo/kanata/releases?utm_source=chatgpt.com
		- [^21]: https://github.com/houmain/keymapper?utm_source=chatgpt.com
		- [^24]: https://github.com/rvaiya/keyd?utm_source=chatgpt.com
		- [^25]: https://github.com/xremap/xremap
		- [^28]: https://github.com/wez/evremap/blob/master/README.md?utm_source=chatgpt.com
		- [^29]: https://github.com/wez/evremap/issues?utm_source=chatgpt.com
		- [^30]: https://github.com/osamuaoki/interception-caps2esc?utm_source=chatgpt.com
		- [^31]: https://github.com/sezanzeb/input-remapper
		- [^32]: https://github.com/sezanzeb/input-remapper?utm_source=chatgpt.com
		- [^33]: https://github.com/xi72yow/input-remapper-rs?utm_source=chatgpt.com
		- [^34]: https://github.com/snyball/hawck?utm_source=chatgpt.com
		- [^35]: https://github.com/kmonad/kmonad?utm_source=chatgpt.com
		- [^36]: https://github.com/kmonad/kmonad/blob/master/doc/quick-reference.md?utm_source=chatgpt.com
		- [^37]: https://github.com/kmonad/kmonad/blob/master/doc/installation.md?plain=1&utm_source=chatgpt.com
		- [^38]: https://github.com/kmonad/kmonad/blob/master/changelog.md?utm_source=chatgpt.com
		- [^39]: https://github.com/kmonad/kmonad
		- [^41]: https://karabiner-elements.pqrs.org/docs/manual/misc/required-macos-settings/?utm_source=chatgpt.com
		- [^42]: https://github.com/pqrs-org/pqrs.org/blob/main/sites/karabiner-elements/content/en/docs/json/root-data-structure/index.md?utm_source=chatgpt.com
		- [^43]: https://doggy8088.github.io/AutoHotkeyDocs/docs/Hotkeys.htm?utm_source=chatgpt.com
		- [^44]: https://doggy8088.github.io/AutoHotkeyDocs/docs/FAQ.htm?utm_source=chatgpt.com
		- [^45]: https://github.com/AutoHotkey/AutoHotkey?utm_source=chatgpt.com
		- [^46]: https://learn.microsoft.com/windows/powertoys/keyboard-manager?utm_source=chatgpt.com
		- [^47]: https://github.com/microsoft/powertoys?utm_source=chatgpt.com
		- [^49]: https://github.com/hammerspoon/hammerspoon?utm_source=chatgpt.com
		- [^51]: https://github.com/oblitum/Interception?utm_source=chatgpt.com
		- [^52]: https://github.com/espanso/espanso
		- [^54]: https://espanso.org/docs/install/linux/?utm_source=chatgpt.com
		- [^55]: https://github.com/autokey/autokey?utm_source=chatgpt.com
		- [^56]: https://github.com/xmichelo/Beeftext?utm_source=chatgpt.com
		- [^57]: https://github.com/ereinaimer/taurine?utm_source=chatgpt.com
		- [^68]: https://espanso.org/docs/configuration/basics/?utm_source=chatgpt.com
		- [^71]: https://github.com/microsoft/WSL/issues/2483?utm_source=chatgpt.com
		- [^72]: https://github.com/microsoft/wslg?utm_source=chatgpt.com
		- [^75]: https://github.com/kmonad/kmonad/blob/master/keymap/tutorial.kbd?utm_source=chatgpt.com
		- [^84]: https://github.com/snyball/Hawck?utm_source=chatgpt.com
		- [^87]: https://learn.microsoft.com/cs-cz/windows/security/threat-protection/security-policy-settings/user-account-control-only-elevate-uiaccess-applications-that-are-installed-in-secure-locations?utm_source=chatgpt.com
