logseq-entity:: [[Logseq/Entity/Software/Project]]

- # [PipeWire](https://pipewire.org/)
	- [pipewire/pipewire on freedesktop.org's GitLab](https://gitlab.freedesktop.org/pipewire/pipewire)
	- The Linux service that carries audio and video between devices and programs: every microphone, speaker and app stream on the desktop passes through it. It replaces PulseAudio and JACK, and it answers programs written for either, so a program that asks PulseAudio for the microphone gets it from PipeWire. [Documentation](https://docs.pipewire.org/)
	- Written in [[C]].
	- WirePlumber is its session manager: it picks the default microphone and speaker and remembers volumes. Its CLI, [`wpctl`](https://pipewire.pages.freedesktop.org/wireplumber/man/wpctl.html), lists devices with `wpctl status`, where a `*` marks the default.
	- `pactl`, PulseAudio's CLI, works against PipeWire too: `pactl info` reports `Server Name: PulseAudio (on PipeWire 1.6.12)` on [[Omarchy]] as of [[2026-12-20 Sun]]. `pw-record` and `pw-play` record and play a file through PipeWire directly.
	- [[CLI/Tool/ffmpeg]] records from it with `-f pulse -i default`, and [[Superwhisper]] records the microphone through it. Trying both: [[LazyVim/Tutorial/Dictate-Into-LazyVim-on-Omarchy]].
