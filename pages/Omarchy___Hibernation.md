logseq-entity:: [[Logseq/Entity/Software/Feature]]
see-also:: [[systemd/oomd]], [[zram]]

- # Omarchy hibernation
	- [[Omarchy]] sets up hibernation with `omarchy-hibernation-setup` and removes it with `omarchy-hibernation-remove`, both in `/usr/share/omarchy/bin`. Both need sudo.
	- The setup makes a btrfs subvolume `/swap` and a swapfile `/swap/swapfile` the size of RAM, adds it to `/etc/fstab` at priority 0, puts `resume=` and `resume_offset=` on the kernel command line, adds the `resume` hook in `/etc/mkinitcpio.conf.d/omarchy_resume.conf`, and rebuilds the boot image with `omarchy-boot-rebuild`.
	- Omarchy's zram config, `/usr/lib/systemd/zram-generator.conf.d/90-omarchy.conf`, expects this swapfile behind zram: "the disk swapfile at pri=0 absorbs cold overflow".
	- Once it is set up, `omarchy-hibernation-available` succeeds and the Omarchy menu offers Hibernate. Lid close and idle still suspend.
