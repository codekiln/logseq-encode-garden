logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Spotify]]
see-also:: [[Spotify/Q/Is-there-a-secure-Spotify-TUI-that-plays-Lossless]]

- # [Spotify Soloist](https://developer.spotify.com/blog/2026-08-13-introducing-spotify-soloist)
	- [spotify/soloist](https://github.com/spotify/soloist) — [[GitHub/Star]] count 135 as of [[2026-12-15 Tue]]. The repository holds only a README; the player is a closed binary downloaded from Spotify's CDN.
	- Spotify's official headless Spotify Connect receiver, announced 2026-08-13 for Linux and Raspberry Pi, and on macOS and Windows since October 2026. It is built on the same playback engine as Spotify's other apps.
	- Plays [[Audio/Lossless]] up to 24-bit/44.1 kHz for Premium. On Linux it runs on x86_64, arm64 and armv7, with PipeWire or PulseAudio.
	- Needs a Soloist API key from the Spotify for Developers dashboard, made by a Premium account and passed with `--api-key` at every start. It pairs once through a Spotify app's device menu and stores the session in `~/.local/share/soloist` ([authentication](https://developer.spotify.com/personal/documentation/soloist/concepts/authentication)).
	- Controlled with `soloist ctl` and an opt-in local WebSocket API, started with `--ws ADDR:PORT`, which has no authentication or TLS ([WebSocket API](https://developer.spotify.com/documentation/soloist/reference/websocket-api)).
	- Each build stops working 90 days after its build date ([downloads and updates](https://developer.spotify.com/personal/documentation/soloist/reference/downloads-and-updates)).
	- [[spotatui]] can run it as its playback engine.
