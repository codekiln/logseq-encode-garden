logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Omarchy/Q/How-do-I-go-back-or-copy-the-URL-in-a-web-app]]

- # What's the best way to control [[Chrome]] with my keyboard, and do [[vim]] keybindings work?
	- Asked [[2026-12-19 Sat]]. Read on [[Omarchy]] 4.6.1 with Google Chrome 159.0.8154.58; Chrome Web Store and GitHub pages read the same day.
	- ## [[AI Answer]]
		- **Short answer:** yes, vim keys work in Chrome through a [[Chrome/Extension]]. Install **[[Vimium]]**: it is on [[Chrome/Extension/Manifest/V3]], has the largest user base, and its keys (`f`, `j`/`k`, `H`/`L`, `J`/`K`, `/`) match what LazyVim already trained into your fingers. For editing text fields with real vim, add **[[Firenvim]]**, which opens your own Neovim inside a textarea. Learn a handful of Chrome's own chords for the pages where extensions can't run.
		- ### Chrome's own keys worth knowing
			- From [Chrome keyboard shortcuts](https://support.google.com/chrome/answer/157179?co=GENIE.Platform%3DDesktop). Linux first, Mac second.
			- | Action | Linux | Mac |
			  |---|---|---|
			  | Focus the address bar | [[⌃]] + [[Key/L]] | [[⌘]] + [[Key/L]] |
			  | New tab | [[⌃]] + [[Key/T]] | [[⌘]] + [[Key/T]] |
			  | Close tab | [[⌃]] + [[Key/W]] | [[⌘]] + [[Key/W]] |
			  | Reopen closed tab | [[⌃]] + [[⇧]] + [[Key/T]] | [[⌘]] + [[⇧]] + [[Key/T]] |
			  | Next / previous tab | [[⌃]] + [[Key/Page-Down]] / [[Key/Page-Up]] | [[⌘]] + [[⌥]] + [[→]] / [[←]] |
			  | Tab 1–8, rightmost tab | [[⌃]] + `1`–`8`, `9` | [[⌘]] + `1`–`8`, `9` |
			  | Back / forward | [[⌥]] + [[←]] / [[→]] | [[⌘]] + [[←]] / [[→]] |
			  | Find, next, previous | [[⌃]] + [[Key/F]], [[⌃]] + [[Key/G]], [[⌃]] + [[⇧]] + [[Key/G]] | [[⌘]] + [[Key/F]], [[⌘]] + [[Key/G]], [[⌘]] + [[⇧]] + [[Key/G]] |
			  | Focus the toolbar | [[⇧]] + [[⌥]] + [[Key/T]] | [[⌘]] + [[⌥]] + [[↑]] or [[↓]] |
			  | Caret browsing | [[Key/F7]] | [[Key/F7]] |
			- These chords are the fallback on pages no extension may touch. The Vimium store listing says: "Google does not allow Vimium to run on this Chrome Web Store page and the Chrome New Tab page, by design."
		- ### The vim-key extensions compared
			- | | Vimium | Vimium C | Surfingkeys |
			  |---|---|---|---|
			  | Store version, updated | 2.4.2, 2026-03-10 | 2.13.1, 2026-11-16 | 1.19.4, 2026-12-08 |
			  | Users, rating | 500K, 4.8 | 60K, 4.8 | 20K, 4.4 |
			  | Manifest V3 | yes, `manifest_version: 3`, Chrome 117+ | yes, `manifest_version: 3`, Chromium 121+ on `master` | not shown: the repo's `src/manifest.json` says 2 |
			  | Link hints | `f`, `F` for a new tab | `f` for links and buttons, `F` | `f` |
			  | Scroll | `j` `k` `d` `u` `gg` `G` | same as Vimium | `j` `k`, `d` `e`, `gg` `G` |
			  | History | `H` `L` | `H` `L` | not stated |
			  | Tabs | `J` `K` or `gT` `gt`, `t`, `x`, `X`, `T` to search | same as Vimium | `E` `R`, `x`, `X`, `T` overlay |
			  | Open URL, bookmark | `o` `O`, `b` `B` | same, plus history | `t`, `b`, `:` for commands |
			  | Find | `/` `n` `N` | `/` `n` `N` | `/` `n` `N` |
			  | Copy URL, focus input | `yy`, `gi` | `yy`, `gi` | not stated |
			  | Visual mode | `v`, `V` | `v`, `V`, caret mode | `v`, caret or range |
			  | Vim inside text fields | no: `i` passes every key to the page until [[Key/Escape]] | `editText` commands you map yourself, such as `map <c-j:i> editText run="auto,forward,line"` | [[⌃]] + `i` opens an Ace editor in vim mode; `:w` writes back |
			  | Off on one site | exclusion rules: a URL pattern, with pass keys or wholly off | key-mapping block and allow lists per site | [[⌥]] + `s` toggles the site; regex `blocklistPattern` |
			  | Config | options page and `map` / `unmap` | options page, synced | a JavaScript settings file; loading it from a local file "needs native host" |
			- Sources: [Vimium on the Chrome Web Store](https://chromewebstore.google.com/detail/vimium/dbepggeogbaibhgnhhndojpepiihcmeb), [philc/vimium README](https://github.com/philc/vimium), [Vimium manifest.json](https://github.com/philc/vimium/blob/master/manifest.json), [Vimium wiki: Disabling Vimium](https://github.com/philc/vimium/wiki/Disabling-Vimium); [Vimium C on the Chrome Web Store](https://chromewebstore.google.com/detail/vimium-c-all-by-keyboard/hfjbmagddngcpeloejdejnfgbamkjaeg), [gdh1995/vimium-c README](https://github.com/gdh1995/vimium-c), [Vimium C wiki: Trigger commands in an input box](https://github.com/gdh1995/vimium-c/wiki/Trigger-commands-in-an-input-box); [Surfingkeys on the Chrome Web Store](https://chromewebstore.google.com/detail/surfingkeys/gfbliohnnapiefjpjlpjnehglfpaknnc), [brookhong/Surfingkeys README](https://github.com/brookhong/Surfingkeys), [Surfingkeys src/manifest.json](https://github.com/brookhong/Surfingkeys/blob/master/src/manifest.json).
			- **Vimium** is the default pick. Its exclusion rules turn it off on sites with their own keys, such as Gmail or GitHub, either wholly or for a list of pass keys only. Its GitHub repository publishes no releases; the store version is the current one.
			- **[Vimium C]([[Person/Dahan-Gong/GitHub/vimium-c]])** is a fork with more commands, per-site key mappings and the `editText` command. Pick it when Vimium's options run out. Its GitHub "Latest" release is an old v1 build; the store holds v2.
			- **Surfingkeys** has the richest text-field editing and a scriptable JavaScript config. The store build is current, but the repository's manifest is still version 2, so whether a newer Chrome keeps running it is the open risk. The store package's manifest was not checked.
			- **Not for Chrome:** [Tridactyl](https://github.com/tridactyl/tridactyl) is "a Vim-like interface for Firefox" only. [qutebrowser](https://qutebrowser.org/) is a separate keyboard-driven browser on QtWebEngine, "based on Chromium", so it would replace Chrome and lose the Claude in Chrome extension.
		- ### Real vim in text fields: Firenvim
			- [glacambre/firenvim](https://github.com/glacambre/firenvim) "Turn[s] your browser into a Neovim client": a textarea becomes your own Neovim, with your LazyVim config, and `:w` writes the text back. "Firefox and Chrome are specifically supported."
			- Install is a lazy.nvim spec, `{ 'glacambre/firenvim', build = ":call firenvim#install(0)" }`, plus the extension from the Chrome Web Store.
			- By default it takes over every textarea you click. Set its takeover to never and call it with [[⌃]] + [[Key/E]] instead, so chat boxes such as claude.ai stay plain. The key can be changed at `chrome://extensions/shortcuts`.
		- ### With Omarchy and Hyprland
			- Omarchy's default bindings in `/usr/share/omarchy/default/hypr/bindings/` all hold [[⌘]] ([[Key/Super]]), apart from media keys and [[⌃]] + [[Key/Space]] for the input method. Vimium's keys are bare letters, so the two never collide. Omarchy's universal copy and paste, [[⌘]] + [[Key/C]] and [[⌘]] + [[Key/V]], keep working inside Chrome.
			- An [[Omarchy/Web-App]] is a Chrome window opened with `--app=` on your regular profile, so extensions installed in Chrome run there too. Omarchy's own `copy-url` extension works in web apps for this reason. With Vimium, `H` goes back and `yy` copies the URL in a web app, beside the chords on [[Omarchy/Q/How-do-I-go-back-or-copy-the-URL-in-a-web-app]].
			- On the Mac the same extensions and keys work; only Chrome's own chords move to [[⌘]].
		- ### What your setup has today
			- No vim-key extension is installed: the Default profile's extensions are Copy URL, 1Password, Obsidian Web Clipper, Readwise, Readwise Exporter, Readwise Highlighter, Download Video, Claude, Okta, ChatGPT, Markway and WhatsApp Slim.
			- Your dotfiles, at `c747f05b`, configure none of these extensions. They leave `chrome-flags.conf` to Omarchy, per [chezmoi/.chezmoidata/omarchy-configs.toml](https://github.com/codekiln/dotfiles/blob/main/chezmoi/.chezmoidata/omarchy-configs.toml). That file loads only Omarchy's `copy-url`, `yt-dlp` and `whatsapp-slim` extensions.
