logseq-entity:: [[Logseq/Entity/Software/Project]]

- # [Superwhisper](https://superwhisper.com/)
	- Voice dictation app: it records the microphone, transcribes the speech with a cloud model or an offline one, and types the text into the focused window.
	- Closed source. A free plan dictates with local Whisper models; Pro adds more, per [Free vs Pro](https://superwhisper.com/docs/billing/plans).
	- Runs on macOS, Windows, iOS, Android and Linux. The macOS app has its own page, [[Mac/App/SuperWhisper]].
	- [Documentation](https://superwhisper.com/docs/get-started/introduction)
	- ## On macOS
		- [[Mac/App/SuperWhisper]], with [[Superwhisper/CLI]]. [[Mac/How-To/Dictate-With-Superwhisper]] gives it the same keys as Omarchy.
	- ## On Linux
		- [Superwhisper for Linux](https://superwhisper.com/linux), announced in [Superwhisper is now on Linux](https://superwhisper.com/blog/linux).
		- On [[Omarchy]] it ships as `superwhisper-bin` from Omarchy's package repository; the build recipe is in [omacom-io/omarchy-pkgs · pkgbuilds/superwhisper-bin](https://github.com/omacom-io/omarchy-pkgs/tree/master/pkgbuilds/superwhisper-bin). Version 1.4.1 runs here as the user service `superwhisper.service`, read with `pacman -Qi superwhisper-bin` on [[2026-12-20 Sun]].
		- [[Omarchy/How-To/Dictate-With-Superwhisper]] covers its keys and how to use it in Claude Code and LazyVim.
		- [[LazyVim/Tutorial/Dictate-Into-LazyVim-on-Omarchy]] is a first session with it, from a microphone check to text in LazyVim.
