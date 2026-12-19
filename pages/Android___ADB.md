logseq-entity:: [[Logseq/Entity/Term]], [[Logseq/Entity/Term/Acronym]]
alias:: [[Android Debug Bridge]]

- # Android Debug Bridge (ADB)
	- A command-line tool that talks to an [[Android]] device over USB or the network: it installs apps, opens a shell, and runs package and settings commands such as `pm` and `am` ([official docs](https://developer.android.com/tools/adb)).
	- The shell normally runs as the unprivileged `shell` user (uid 2000). Root ADB means that shell runs as root, either because the build allows it or because the firmware ships `su`; see [[Android/Root]].
	- On a photo frame, ADB is the way in: [[Frameo/Explanation/How-a-Frameo-Frame-Becomes-a-Dashboard-Without-Replacing-Android]].
