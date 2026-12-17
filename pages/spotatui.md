logseq-entity:: [[Logseq/Entity/Software/Project]]
see-also:: [[Spotify/Q/Is-there-a-secure-Spotify-TUI-that-plays-Lossless]]

- # [spotatui](https://spotatui.com)
	- [LargeModGames/spotatui](https://github.com/LargeModGames/spotatui) — [[GitHub/Star]] count 1,923 as of [[2026-12-15 Tue]]
	- A Spotify client for the terminal and the desktop, forked in 2025 from [[spotify-tui]]. It also plays YouTube, local files, Subsonic and Navidrome, radio and Qobuz in one queue.
	- Written in [[Rust]]. MIT license.
	- Streams Spotify through its own librespot by default, at up to 320 kbps. With `playback_engine: soloist` it runs Spotify Soloist, Spotify's official headless player, which plays [[Audio/Lossless]] for Premium ([docs/soloist.md](https://github.com/LargeModGames/spotatui/blob/main/docs/soloist.md)).
	- Keeps the Soloist API key in plaintext in `soloist_credentials.yml` beside `config.yml`, or reads it from `SPOTATUI_SOLOIST_API_KEY`.
	- `Cargo.lock` on `main` had 846 package entries on [[2026-12-15 Tue]].
