logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Spotify]]
see-also:: [[Spotify/Q/Is-there-a-secure-Spotify-TUI-that-plays-Lossless]], [[Person/codekiln/GitHub/logseq-gardener/Idea/Spotify-Block-That-Plays-on-the-Site-and-in-Neovim]]

- # [Spotify Soloist](https://developer.spotify.com/blog/2026-08-13-introducing-spotify-soloist)
	- [spotify/soloist](https://github.com/spotify/soloist) — [[GitHub/Star]] count 135 as of [[2026-12-15 Tue]]. The repository holds only a README; the player is a closed binary downloaded from Spotify's CDN.
	- Spotify's official headless Spotify Connect receiver, announced 2026-08-13 for Linux and Raspberry Pi, and on macOS and Windows since October 2026. It is built on the same playback engine as Spotify's other apps.
	- Plays [[Audio/Lossless]] up to 24-bit/44.1 kHz for Premium. On Linux it runs on x86_64, arm64 and armv7, with PipeWire or PulseAudio.
	- Needs a Soloist API key from the [Spotify for Developers dashboard](https://developer.spotify.com/dashboard/soloist), made by a Premium account. Since v1.4.0, `soloist setup-api-key` reads it from stdin and saves it, so it stays off the command line; `--api-key` overrides the saved key for one run. It pairs once through a Spotify app's device menu and stores the session in `~/.local/share/soloist` ([authentication](https://developer.spotify.com/personal/documentation/soloist/concepts/authentication)).
	- Controlled with `soloist ctl` and an opt-in local WebSocket API, started with `--ws ADDR:PORT`, which has no authentication or TLS ([WebSocket API](https://developer.spotify.com/documentation/soloist/reference/websocket-api)).
	- Each build stops working 90 days after its build date ([downloads and updates](https://developer.spotify.com/personal/documentation/soloist/reference/downloads-and-updates)).
	- [[spotatui]] can run it as its playback engine.
	- ## Tried on [[Omarchy]], [[2026-12-17 Thu]]
		- Version 2.0.0.37 downloads without a login from `https://soloist-builds.spotifycdn.com/soloist_release_x86_64.tar.gz`. Spotify publishes no checksum or signature for it. The archive holds the `soloist` binary (36 MB, linked only against libc, libm and libatomic), `CHANGELOG.md` and `THIRD_PARTY_LICENSES.txt`.
		- `setup-api-key` saves the key to `~/.local/share/soloist/credentials/api_key` with mode `644`, readable by every local user. Tighten it with `chmod 700 ~/.local/share/soloist` and `chmod 600` on the key file.
		- Started with `soloist -n <device-name> --ws 127.0.0.1:0`. The WebSocket then listens on loopback only, but Soloist also opens a Spotify Connect discovery port on `0.0.0.0` and mDNS on UDP 5353 for as long as it runs.
		- Pairing needs a full Spotify app that discovers Connect devices on the local network. The web player lists only devices already signed in, so it can't pair a new one.
		- On a shared campus network, with ufw blocking inbound traffic, a phone can't discover it. The desktop app on the same machine, installed with `sudo pacman -S spotify`, found it and paired at once, with no firewall change. Later starts restore the session without pairing again.
		- Streaming quality is set per device in the controlling app, under Settings, Audio quality. With the Soloist device set to Lossless, quality changed at the next track, and the app's player bar showed the Lossless badge for playback on the Soloist device. Cached tracks grew from about 180 kbps to about 850–1,100 kbps.
		- `soloist ctl now --json` returns the track, album, artist and context URIs with names, cover art, position and the available actions. `soloist ctl trace` streams playback events. Neither reports the audio format or quality.
