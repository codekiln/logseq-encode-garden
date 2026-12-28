logseq-entity:: [[Logseq/Entity/Software/Feature]]
see-also:: [[Omarchy/Hibernation]], [[systemd/oomd]]

- # [zram](https://docs.kernel.org/admin-guide/blockdev/zram.html)
	- A Linux kernel block device held in RAM, compressed. Used as swap, it moves idle pages into a smaller compressed copy in memory instead of to disk.
	- [[Omarchy]] makes one with zram-generator, sized `min(ram / 2, 8192)` MiB, `lzo-rle`, swap priority 100, in `/usr/lib/systemd/zram-generator.conf.d/90-omarchy.conf`.
	- A page leaves zram only when a program touches it again, so idle programs keep it full.
