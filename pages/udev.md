logseq-entity:: [[Logseq/Entity/Software/Project]]

- # [udev](https://www.freedesktop.org/software/systemd/man/latest/udev.html)
	- Repository: [systemd/systemd](https://github.com/systemd/systemd), where udev lives as `systemd-udevd`.
	- The Linux device manager. When a device such as a keyboard appears, it runs the rules in `/usr/lib/udev/rules.d` and `/etc/udev/rules.d` and gives the device properties from its hardware database, the files in `/usr/lib/udev/hwdb.d` and `/etc/udev/hwdb.d`.
	- A `KEYBOARD_KEY_<scancode>=<key>` property in the hardware database makes udev change one entry in that keyboard's scancode table in the kernel. [[ESCAPS]] uses this to make [[Key/Caps-Lock]] send [[Key/Escape]].
	- Written in C.
