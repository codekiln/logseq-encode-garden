alias:: [[Lossless Audio]]
logseq-entity:: [[Logseq/Entity/Term]]

- # Lossless Audio
	- Audio stored or streamed with [[Loss/less]] compression, so decoding gives back the PCM samples exactly. FLAC and ALAC are the common formats.
	- "Lossless" is measured against the PCM master at that master's bit depth and sample rate, not against the original performance. A 16-bit/44.1 kHz stream is lossless when it matches a 16-bit/44.1 kHz master bit for bit. State the bit depth and sample rate when they matter; "hi-res" has no fixed meaning.
	- The exactness lasts only as far as the playback path. Bluetooth re-encodes audio with a lossy codec, so a lossless stream played over Bluetooth earbuds arrives [[Loss/y]].
	- [[Spotify]]'s Lossless setting streams FLAC at up to 24-bit/44.1 kHz, for Premium, in its apps but not its web player ([Spotify newsroom, 2025-09-10](https://newsroom.spotify.com/2025-09-10/lossless-listening-arrives-on-spotify-premium-with-a-richer-more-detailed-listening-experience/)). Its regular streams are lossy. See [[Omarchy/Q/Does-Spotify-Lossless-need-anything-beyond-what-Omarchy-ships]].
