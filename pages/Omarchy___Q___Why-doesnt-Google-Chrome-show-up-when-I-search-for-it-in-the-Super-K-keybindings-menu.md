logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Omarchy/Manual/Coming-From-Mac-or-Windows]]

- # Why doesn't Google Chrome show up when I search for it in the `Super + K` keybindings menu in [[Omarchy]]?
	- Asked [[2026-12-29 Tue]], from a note on [[Omarchy/Manual/Coming-From-Mac-or-Windows]]. Read from the installed Omarchy 4.6.1-1 under `/usr/share/omarchy`. Check after an upgrade.
	- ## [[AI Answer]]
		- **Short answer:** the binding is not named after Chrome. Omarchy labels it "Browser", because the key opens whichever browser is the default. Search the menu for `Browser`.
		- `default/hypr/bindings/applications.lua` has `o.bind("SUPER + SHIFT + RETURN", "Browser", { omarchy = "browser" })`, plus `SUPER + SHIFT + B` as "Browser" and `SUPER + SHIFT + ALT + B` as "Browser (private)". No file under `default/hypr` contains the words "Google Chrome".
		- `omarchy-menu-keybindings` builds its rows from each bind's description and key (it reads `description` and `key` from the Lua binds), so the only words to match are those descriptions.
		- The "Browser" key runs `omarchy-launch-browser`, which looks up the default browser through `omarchy-cmd-default-browser` and starts its `Exec=` line. `omarchy default browser chrome` (or *Setup > Defaults > Browser*) is what makes that Chrome; the name Chrome appears only in `omarchy-default-browser`, never in the bindings.
		- **Not verified:** I read the menu script but did not open the menu and type "Google Chrome" to watch the result.
