logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LV4AD/Ch/02 Modal Editing]], [[Omarchy/How-To/Dictate-With-Superwhisper]]

- # How do I map [[Key/Caps-Lock]] to [[Key/Escape]] for [[LazyVim]] on [[Omarchy]], [[macOS]], [[Windows]] and [[WSL]], and what breaks?
	- ## [[AI Answer]]
		- **Short answer:** remap the key in the operating system, never in Neovim, so every terminal, browser and dialog gets the same Escape. Use each platform's built-in remap for a plain Caps Lock → Escape: an XKB option on Omarchy, `hidutil` on macOS, a Scancode Map in the Windows registry. [[WSL]] needs nothing of its own, because Windows hands it keys that are already remapped. On Omarchy, Caps Lock is Omarchy's Compose key when [[⇧]] is held, so the remap keeps [[⇧]] + Caps Lock as Compose and moves Caps Lock itself to both [[⇧]] keys together.
		- ### What [[LV4AD]] says
			- One sentence in [[LV4AD/Ch/02 Modal Editing]]: "A lot of modal users replace the useless `Capslock` with the `Escape` key. (For non-modal paradigms it can be more comfortable to remap `Capslock` to the commonly-held `Control` key, especially on laptop keyboards)." It leaves the how to the operating system and recommends no `jk` mapping or plugin. Source: [chapter 2, section 2.1](https://lazyvim-ambitious-devs.phillips.codes/course/chapter-2/#_introduction_to_modal_editing).
		- ### What Caps Lock does on Omarchy today
			- Read on Omarchy 4.6.1 with Hyprland 0.57.2 on [[2026-12-20 Sun]].
			- Caps Lock toggles capitals, and [[⇧]] + Caps Lock is the Compose key. Omarchy sets `kb_options = "omarchy:shift_caps_compose"` in `/usr/share/omarchy/default/hypr/input.lua`, lines 24–26, and defines that option itself in `/etc/xkb/symbols/omarchy` and `/etc/xkb/rules/evdev`, since stock XKB has no such option. `hyprctl devices` shows it on every keyboard, the Keychron K2 included.
			- Compose starts the sequences in `~/.XCompose`, which includes Omarchy's `/usr/share/omarchy/default/xcompose`: Compose `m` `s` types 😄, Compose `space` `n` types your name, and so on. [[Fcitx5]] runs as `omarchy-fcitx5.service` so those sequences reach Wayland apps.
			- `~/.config/hypr/input.lua` holds only Omarchy's commented examples, so nothing of codekiln's changes the key today.
			- No Hyprland binding uses Caps Lock. One uses Escape: [[⌘]] + Escape opens Omarchy's system menu (`/usr/share/omarchy/default/hypr/bindings/utilities.lua`, line 10).
			- [[Fcitx5]]'s own hotkeys (`~/.config/fcitx5/config`) use `Zenkaku_Hankaku`, `Hangul` and a lone Left Shift, not Caps Lock.
			- [[Superwhisper]] binds Escape as its cancel-recording key (`~/.config/superwhisper/preferences.json`, `"cancelRecordingShortcut": "Escape"`; bound at `~/.config/superwhisper/shortcuts.lua`, line 191). Its Hyprland hook also counts presses of the physical Caps Lock key to guess the Caps Lock state (`shortcuts.lua`, line 55) and passes that guess only to auto-vocabulary capture, which is off.
			- The Omarchy login greeter compiles its own keymap with `kb_options = ""` (`/usr/share/omarchy/default/splash/greeter.lua`, line 13), and Linux TTYs use the console keymap, so neither sees a Hyprland remap.
		- ### What breaks when Caps Lock sends Escape on Omarchy
			- | What | After the remap |
			  |------|-----------------|
			  | Typing capitals with Caps Lock | Moves to both [[⇧]] keys together (`shift:both_capslock`). |
			  | Compose and Omarchy's emoji sequences | Unchanged, if the remap keeps [[⇧]] + Caps Lock as Compose. Plain `caps:escape` would lose them. |
			  | [[⌘]] + Caps Lock | Opens Omarchy's system menu, as [[⌘]] + Escape does. |
			  | Caps Lock during a [[Superwhisper]] dictation | Cancels the dictation, as Escape does now. Leaving insert mode mid-dictation throws the dictation away. |
			  | Superwhisper's Caps Lock guess | Drifts, since the physical key no longer toggles Caps Lock. Harmless while auto-vocabulary is off. |
			  | Login greeter and TTYs | Caps Lock is still Caps Lock there. A password typed at the greeter is unaffected. |
			  | Caps Lock key repeat | None. XKB marks the key `repeat= No`, so holding it sends one Escape. |
		- ### The options
			- | Option | What Caps Lock does | Cost |
			  |--------|---------------------|------|
			  | `caps:escape` (XKB) | Escape on every level | Loses Omarchy's [[⇧]] + Caps Lock Compose, since it overrides Omarchy's option. |
			  | `caps:escape_shifted_capslock` (XKB) | Escape; [[⇧]] + Caps Lock is Caps Lock | Loses Compose. |
			  | `caps:swapescape` (XKB) | Escape, and the Escape key becomes Caps Lock | Loses Compose, and a stray press of the real Escape key turns on capitals. |
			  | Custom XKB option: Escape, [[⇧]] + Caps Lock Compose, plus `shift:both_capslock` | Escape; Compose kept; Caps Lock on both [[⇧]] keys | A user rules file has to include Omarchy's `/etc/xkb` rules, or Omarchy's option disappears. |
			  | Tap for Escape, hold for [[Key/Control]]: [keyd](https://github.com/rvaiya/keyd), [kanata](https://github.com/jtroo/kanata), xremap on Linux; [Karabiner-Elements](https://karabiner-elements.pqrs.org/) on macOS | Escape on a tap, Control while held | A daemon with root or input-group access on Linux, a driver on macOS, and a tap-timing delay to get used to. kanata runs on Linux, macOS and Windows from one config file. |
			  | `jk` or `jj` in Neovim, as [better-escape.nvim](https://github.com/max397574/better-escape.nvim) does | Caps Lock unchanged | Works only inside Neovim. LazyVim does not ship it: its `<esc>` mapping (`lua/lazyvim/config/keymaps.lua`, lines 51–56, at commit `855de226`) clears search highlights and stops a snippet, and `Control-[` sends the same Escape byte in a terminal. |
			- XKB option names and descriptions are from `/usr/share/X11/xkb/rules/evdev.lst`, lines 908–910 and 982.
		- ### Recommendation per platform
			- **Omarchy:** the custom XKB option, managed in the dotfiles as a Hyprland `kb_options` override with a user XKB rules file. It needs no root, no daemon and no new package, keeps Compose, and reverting it is one line. libxkbcommon reads `$XDG_CONFIG_HOME/xkb` before `/etc/xkb` ([user configuration docs](https://xkbcommon.org/doc/current/user-configuration.html)), so the user rules file starts with `! include %E/evdev` to keep Omarchy's option. `xkbcli compile-keymap --layout us --options "<option>,shift:both_capslock"` with libxkbcommon 1.13.2 gave Caps Lock `[Escape, Multi_key]` and Left Shift `[Shift_L, Caps_Lock]`, and Omarchy's option still compiled.
			- **macOS:** `hidutil property --set '{"UserKeyMapping":[{"HIDKeyboardModifierMappingSrc":0x700000039,"HIDKeyboardModifierMappingDst":0x700000029}]}'`, run at login by a LaunchAgent in the dotfiles. The codes are Caps Lock and Escape from Apple's [TN2450, Remapping Keys in macOS 10.12 Sierra](https://developer.apple.com/library/archive/technotes/tn2450/_index.html). System Settings → Keyboard → Keyboard Shortcuts → Modifier Keys does the same per keyboard, but is not in the dotfiles.
			- **Windows and WSL:** a `Scancode Map` value under `HKLM\SYSTEM\CurrentControlSet\Control\Keyboard Layout` mapping Caps Lock (`0x3A`) to Escape (`0x01`), per Microsoft's [scan code mapper for keyboards](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/keyboard-and-mouse-class-drivers#scan-code-mapper-for-keyboards). It needs admin and a sign-out, and runs with no app. [PowerToys Keyboard Manager](https://learn.microsoft.com/en-us/windows/powertoys/keyboard-manager) does the same without admin, but only while PowerToys runs. Either one reaches WSL terminals, since Windows Terminal and WezTerm receive keys after the remap.
			- **Later, the same key everywhere with hold-for-Control:** one kanata config in the dotfiles for all three platforms.
		- ### Status
			- Omarchy: in the dotfiles since [codekiln/dotfiles#843 Omarchy: Caps Lock sends Escape, Shift+Caps stays Compose, both Shifts toggle Caps Lock](https://github.com/codekiln/dotfiles/pull/843). `~/.config/hypr/dotfiles.lua` sets `kb_options = "dotfiles:caps_escape_shift_compose,shift:both_capslock"`, and `~/.config/xkb/rules/evdev` and `~/.config/xkb/symbols/dotfiles` define the option. To undo it for one session: `hyprctl keyword input:kb_options omarchy:shift_caps_compose`.
			- macOS: [codekiln/dotfiles#840 macOS: Caps Lock sends Escape through a hidutil LaunchAgent](https://github.com/codekiln/dotfiles/issues/840), open until it is tested on a Mac.
			- Windows and WSL: [codekiln/dotfiles#841 Windows and WSL: Caps Lock sends Escape through a Scancode Map](https://github.com/codekiln/dotfiles/issues/841), open until it is tested on Windows.
			- Tap for Escape, hold for Control: [codekiln/dotfiles#839 Omarchy: tap Caps Lock for Escape, hold it for Control (keyd or kanata)](https://github.com/codekiln/dotfiles/issues/839).
			- A mapping below XKB, with no program running: [[ESCAPS]] proposes one entry in the kernel's scancode table on Omarchy, so the login greeter and the text consoles get Escape too and a held key repeats. It costs [[⇧]] + Caps Lock as Compose unless Compose moves; the proposal asks me which. [codekiln/dotfiles#861 Wire ESCAPS into the Omarchy privileged install and the macOS setup](https://github.com/codekiln/dotfiles/issues/861).
