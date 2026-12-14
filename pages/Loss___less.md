alias:: [[Lossless]], [[Lossless Compression]]
logseq-entity:: [[Logseq/Entity/Term]]

- # Lossless
	- Compression is lossless when decompressing gives back the input bit for bit: `decompress(compress(x)) == x`. The opposite is [[Loss/y]].
	- Lossless compression saves space only by removing redundancy, so how far data shrinks depends on how predictable it is. Text and source code shrink a lot; data that is already compressed, or random, barely shrinks at all.
	- **Examples** — gzip and zlib (DEFLATE), zstd, xz, git's packfiles, ZIP; PNG for images; FLAC and ALAC for audio ([[Audio/Lossless]]).
	- **Gains** — an exact round trip. A file can be edited, re-encoded, converted to another lossless format and archived any number of times without changing.
	- **Costs** — larger files and more bandwidth than a lossy copy of the same media, often several times larger for audio and images.
	- **Too far** — paying for lossless where the exactness can't survive the path, such as streaming FLAC to Bluetooth earbuds, whose link re-encodes the audio with a lossy codec anyway.
	- ## How the balance is struck
		- Code, text, configuration, executables and archives have to be lossless, because a single changed bit can break them.
		- For media that people only see or hear, keep the master lossless and make lossy copies for delivery. Every edit and every re-encode starts from the lossless master, which avoids the generational loss described on [[Loss/y]].
		- Storage and bandwidth costs decide where delivery switches to lossy.
