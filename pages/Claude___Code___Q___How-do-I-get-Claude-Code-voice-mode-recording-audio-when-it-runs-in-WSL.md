logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Claude/Code/Q/Does Claude Code have a dictation or voice-to-text command like Claude Desktop?]]

- # How do I get [[Claude/Code]]'s `/voice` mode recording audio when it runs in WSL?
	- Observed 2026-12-09 on [[Windows]] 11, WSL2 Ubuntu 24.04, Claude Code 2.1.339: `/voice` reports "Voice mode could not find a working audio recorder in WSL. WSL2 with WSLg provides audio via PulseAudio — install SoX with its PulseAudio backend (sudo apt install sox libsox-fmt-pulse) so Claude Code can record through it. If WSLg is not available (for example WSL1), run Claude Code in native Windows instead."
	- ## [[AI Answer]]
		- **Short answer:** if WSLg is running, install SoX with its PulseAudio backend: `sudo apt install sox libsox-fmt-pulse`. Then allow desktop apps to use the microphone in Windows and run `/voice` again. Installing `sox` alone does not work, because it brings only the ALSA backend and WSL has no `/dev/snd` device.
		- [[Answer/Official]] from [Voice dictation - Claude Code Docs](https://code.claude.com/docs/en/voice-dictation): "WSLg routes audio through PulseAudio rather than an ALSA device, so SoX needs its PulseAudio backend installed explicitly. Run `sudo apt install sox libsox-fmt-pulse`. Installing `sox` alone pulls in the ALSA backend, which cannot record on WSL because there is no `/dev/snd` device."
		- **How Claude Code records on Linux**
			- It tries a built-in native module first. If that module cannot load, it falls back to `arecord` from ALSA utils or `rec` from SoX, per the same page. The error above means the native module did not load and neither fallback was found.
			- `arecord` cannot help in WSL, since it records from ALSA devices under `/dev/snd`. SoX's `rec` with `libsox-fmt-pulse` records from the PulseAudio server that WSLg provides.
		- **Check that WSLg audio is there first**
			- WSLg runs a PulseAudio server for both microphone and speakers and sets `DISPLAY`, `WAYLAND_DISPLAY` and `PULSE_SERVER` in the distro, per the [WSLg README](https://github.com/microsoft/wslg).
			- `echo $PULSE_SERVER` should print `unix:/mnt/wslg/PulseServer`, and `ls -l /mnt/wslg/PulseServer` should show a socket.
			- `/mnt/wslg/pulseaudio.log` errors about `module-console-kit` and a first failed RDP sink connection are normal at start-up. What matters is a later line saying the RDP sink connected.
			- If `/mnt/wslg` is missing, run `wsl --update` and then `wsl --shutdown` from an elevated PowerShell, per [Run Linux GUI apps on WSL](https://learn.microsoft.com/en-us/windows/wsl/tutorials/gui-apps). Also check that `.wslconfig` does not set `guiApplications=false` under `[wsl2]`.
			- `PULSE_SERVER` reaches tmux panes through the shell's environment. A tmux server started before WSLg came up may lack it. Check with `echo $PULSE_SERVER` inside the pane.
		- **Windows side**
			- WSLg reaches the microphone as a Windows desktop app. In Settings → Privacy & security → Microphone, turn on microphone access and "Let desktop apps access your microphone".
			- If Claude Code then says "No audio detected from microphone", pick the right device in Settings → System → Sound → Input, per the [Voice dictation troubleshooting](https://code.claude.com/docs/en/voice-dictation).
		- **Other requirements**
			- `/voice` needs a claude.ai sign-in. It is off with an API key, Bedrock, Vertex or Foundry, and it does not work over SSH.
		- **Test the recorder outside Claude Code**
			- `rec -q -c 1 -r 16000 /tmp/voice-test.wav trim 0 3` records three seconds. `play /tmp/voice-test.wav` plays it back.
			- `pactl info` and `pactl list short sources` come from `pulseaudio-utils`, which is optional. They show whether the WSLg server answers and which input source it offers.
		- **What to run**
			- `sudo apt install sox libsox-fmt-pulse`
			- `rec -q -c 1 -r 16000 /tmp/voice-test.wav trim 0 3 && play /tmp/voice-test.wav`
			- In Windows, turn on Settings → Privacy & security → Microphone → "Let desktop apps access your microphone".
			- Restart Claude Code and run `/voice`.
