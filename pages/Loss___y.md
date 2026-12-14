alias:: [[Lossy]], [[Lossy Compression]]
logseq-entity:: [[Logseq/Entity/Term]]

- # Lossy
	- Compression is lossy when decompressing gives back only an approximation of the input. The encoder throws away what a perceptual model says people won't notice. The opposite is [[Loss/less]].
	- **Examples** — MP3, AAC, Ogg Vorbis and Opus for audio; JPEG and WebP's lossy mode for images; H.264, H.265 and AV1 for video. Bluetooth audio codecs such as SBC, AAC and LDAC are lossy too.
	- **Gains** — files often an order of magnitude smaller than the lossless original, with a bitrate the encoder can be told to hit.
	- **Costs** — the discarded detail is gone for good. Each decode and re-encode discards more (generational loss), so a lossy file is a poor starting point for editing.
	- **Too far** — a bitrate low enough to produce audible or visible artifacts, or a lossy file kept as the only master.
	- How the two are balanced is on [[Loss/less]].
