logseq-entity:: [[Logseq/Entity/Software/Feature]]

- # [Omarchy Web Apps](https://omarchy.org/manual/web-apps/)
	- A website opened as its own app: an entry in the app launcher (SUPER + SPACE) that opens the site in a browser window with no tabs or address bar, so it sits among the [[Hyprland]] windows like a native program.
	- ## How it works
		- Each web app is a `.desktop` file in `~/.local/share/applications/` whose `Exec=` line runs `omarchy-launch-webapp <url>`.
		- `omarchy-launch-webapp` starts the default browser with `--app=<url>`. That works only in a Chromium-based browser (Chrome, Chromium, Brave, Edge, Opera, Vivaldi, Helium); with any other default it falls back to Google Chrome, which new installs have.
		- The browser names the window after the URL's host and path, such as `chrome-open.spotify.com__-Default`, and the launcher records that name in `StartupWMClass=` so the window is recognised as the app.
		- `omarchy-launch-or-focus-webapp` brings an open web app's window forward instead of opening a second one.
		- A web app shares the browser's profile, so signing in to a site in the regular browser signs the web app in too. The manual suggests signing in there first, because the frameless window works poorly with password managers.
	- ## Adding and removing
		- Omarchy menu → Install → Web App runs `omarchy-webapp-install`, which asks for a name, a URL and an icon URL when the site has no usable favicon.
		- Omarchy menu → Remove → Web App runs `omarchy-webapp-remove`.
		- Both scripts take arguments, so a dotfiles setup can declare web apps instead of adding them by hand: `omarchy-webapp-install <name> <url> <icon>`.
	- ## Web apps a fresh install ships
		- HEY, Basecamp, ChatGPT, Grok, WhatsApp, Google Messages, Google Photos, Google Maps, Google Contacts, X, YouTube, Netflix, Zoom, Discord and Spotify.
		- Several have key bindings, such as SUPER + SHIFT + A for ChatGPT and SUPER + SHIFT + Y for YouTube.
	- ## Limits
		- A web app is the website, so it has only what the site offers in a browser. Spotify's web player has no Lossless playback, for example: [[Omarchy/Q/Does-Spotify-Lossless-need-anything-beyond-what-Omarchy-ships]].
		- The ChatGPT web app and the ChatGPT desktop app both appear as ChatGPT in the launcher: [[Omarchy/Q/How-is-the-native-ChatGPT-desktop-app-installed-and-run-on-Omarchy]].
