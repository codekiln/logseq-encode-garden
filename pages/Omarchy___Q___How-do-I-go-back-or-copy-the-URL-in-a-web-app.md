logseq-entity:: [[Logseq/Entity/Question]]

- # How do I go back or copy the URL in an [[Omarchy/Web-App]], such as Spotify or the Omarchy manual?
	- Asked [[2026-12-18 Fri]]. Read from Omarchy's Chromium files on [[Omarchy/v/4/6/1]], where the default browser is Google Chrome.
	- ## [[AI Answer]]
		- **Short answer:** an Omarchy web app is a Chrome window opened with `--app=<url>`, so Chrome's own keys work in it. [[Key/Alt]] + [[Key/Left]] goes back, and [[Key/Alt]] + [[Key/Shift]] + [[Key/L]] copies the URL.
		- **Which windows these are** — Omarchy calls them web apps. Spotify is one, and so is the manual: `omarchy-launch-manual` runs `omarchy-launch-webapp https://omarchy.org/manual/`, which starts the default browser with `--app=`.
		- **Navigate** — these are Chrome's keys for Windows and Linux, from [Chrome keyboard shortcuts](https://support.google.com/chrome/answer/157179?co=GENIE.Platform%3DDesktop):
			- [[Key/Alt]] + [[Key/Left]] — back.
			- [[Key/Alt]] + [[Key/Right]] — forward.
			- [[Key/Control]] + [[Key/R]] or [[Key/F5]] — reload.
			- Right-clicking an empty part of the page opens Chrome's page menu, which also has Back, Forward and Reload.
		- **Copy the URL** — [[Answer/Official]] from [Omarchy manual: Web Apps](https://omarchy.org/manual/web-apps/): "When you're in a web app, you can copy the current URL to the clipboard using `Shift + Alt + L`." The [hotkeys page](https://omarchy.org/manual/hotkeys/) lists it as "Copy current URL from webapp or browser", so it works in a regular Chrome window too.
			- The key comes from a Chrome extension Omarchy ships, not from [[Hyprland]]. `~/.config/chrome-flags.conf` loads `/usr/share/omarchy/default/chromium/extensions/copy-url`, whose manifest binds the `copy-url` command to `Alt+Shift+L`. It hands the URL to the `com.omarchy.copy_url` native messaging host, which puts it on the clipboard.
			- If the key does nothing, check that the extension is listed at `chrome://extensions/shortcuts` in your regular Chrome window, which shares the profile.
