logseq-entity:: [[Logseq/Entity/Software/Project]]

- # [hidutil](https://developer.apple.com/library/archive/technotes/tn2450/_index.html)
	- Command-line tool that ships with macOS at `/usr/bin/hidutil`. `hidutil property --set '{"UserKeyMapping":[...]}'` tells macOS's keyboard event system to turn one key into another, with no root and no other program left running.
	- Apple documents it in Technical Note TN2450, Remapping Keys in macOS 10.12 Sierra. The mapping is lost at restart, and when the last keyboard disconnects.
	- [[ESCAPS]] runs it once at login to make [[Key/Caps-Lock]] send [[Key/Escape]].
