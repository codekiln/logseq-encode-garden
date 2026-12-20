tags:: [[Diataxis/Tutorial]]
logseq-entity:: [[Logseq/Entity/Diataxis/Tutorial]]
see-also:: [[Omarchy/How-To/Dictate-With-Superwhisper]], [[LazyVim/Q/Is-my-system-ready-to-dictate-into-LazyVim-on-Omarchy]]

- # Tutorial: Dictate Into [[LazyVim]] on [[Omarchy]]
	- ## What You'll Create
		- A scratch file in LazyVim with three sentences you spoke instead of typed: one through Omarchy's push-to-talk key, one through its hands-free key, and one through LazyVim's own `<leader>v`.
	- ## Prerequisites
		- Omarchy with [[Superwhisper]] installed, and the LazyVim config from [[My/Dotfiles]], which brings `<leader>v` and [[CLI/Tool/ffmpeg]]. [[LazyVim/Q/Is-my-system-ready-to-dictate-into-LazyVim-on-Omarchy]] records that this machine had all of it on [[2026-12-20 Sun]].
		- A microphone. Here it is the Zoom H5, a field recorder plugged in over USB, which shows up as `Handy Recorder stereo mix`. Switch it on and choose its audio-interface mode before you start.
		- Internet. Superwhisper is in cloud mode here, so what you say is uploaded to Superwhisper's servers to be transcribed. Say nothing in this session you would not send them; [[Omarchy/How-To/Dictate-With-Superwhisper]] says how to switch to the offline models.
	- ## Learning Goals
		- See your microphone the way Linux sees it, record from it and hear the recording.
		- Dictate into LazyVim's insert mode with Omarchy's keys, and into normal mode with `<leader>v`.
		- Know which piece to check when no text appears.
	- ## The pieces we will meet
		- Dictation here is a relay: the microphone's sound goes through [[PipeWire]], a recorder captures it, a [[Speech-to-Text]] model turns it into words, and something puts the words into Neovim. We will meet each piece the first time it does something, and we will not need more than a sentence about any of them.
	- ## Steps
		- ### 1. See the microphone
			- Open a terminal and run:
				- ~~~bash
				  wpctl status
				  ~~~
			- [[PipeWire]] is the Linux service that every microphone and speaker goes through, and `wpctl` is the CLI of WirePlumber, the part of PipeWire that picks the default devices.
			- You will see an `Audio` tree. Under `Sources`, the microphones, notice the line with a `*`: that is the default microphone, the one every recorder in this tutorial uses.
				- ~~~
				  ├─ Sources:
				  │  *   59. Handy Recorder stereo mix Analog Stereo [vol: 1.00]
				  ~~~
			- `vol: 1.00` means PipeWire passes the microphone through at full volume. Your number after the `.` may differ; the `*` is what matters.
			- Now check that it is not muted:
				- ~~~bash
				  pactl get-source-mute @DEFAULT_SOURCE@
				  ~~~
			- You will see `Mute: no`. `pactl` is PulseAudio's CLI; PipeWire answers it as if it were PulseAudio, which is also how ffmpeg finds the microphone in the next step.
		- ### 2. Record three seconds and play them back
			- Run this, and count *one, two, three* out loud while it records:
				- ~~~bash
				  ffmpeg -hide_banner -f pulse -i default -t 3 -ac 1 -ar 16000 -c:a pcm_s16le -y /tmp/mic-test.wav
				  ~~~
			- [[CLI/Tool/ffmpeg]] is a command-line recorder and converter; [[My/Dotfiles]] install it with [[mise]]. `-f pulse -i default` records the default microphone through PipeWire, `-t 3` stops after three seconds, and `-ac 1 -ar 16000 -c:a pcm_s16le` makes the 16 kHz mono WAV that LazyVim's `<leader>v` makes too, so this is the very recording path step 5 uses. The flags are in [FFmpeg Devices · pulse](https://ffmpeg.org/ffmpeg-devices.html#pulse).
			- The prompt comes back after three seconds with no output. Now listen to it:
				- ~~~bash
				  pw-play /tmp/mic-test.wav
				  ~~~
			- You will hear yourself counting. The sound comes out of the default speaker, the `*` line under `Sinks` in `wpctl status`; here that is the H5 too, so plug headphones into the H5.
		- ### 3. Check the levels
			- Hearing yourself proves the path works. Numbers tell you whether it is loud enough to transcribe well:
				- ~~~bash
				  ffmpeg -hide_banner -i /tmp/mic-test.wav -af volumedetect -f null - 2>&1 | grep _volume
				  ~~~
			- You will see two lines. They are in decibels below the loudest sound a WAV can hold, which is 0 dB:
				- ~~~
				  mean_volume: -30.1 dB
				  max_volume: -9.8 dB
				  ~~~
			- Notice `max_volume`. With you speaking, it should land somewhere between about −20 dB and −3 dB. A silent room on this machine read −32.6 dB on [[2026-12-20 Sun]], so a number near that means the microphone did not hear you; 0.0 dB means the speech clipped. Turn the H5's input knob up or down and repeat steps 2 and 3. The filter is documented at [FFmpeg Filters · volumedetect](https://ffmpeg.org/ffmpeg-filters.html#volumedetect).
		- ### 4. Dictate with Omarchy's keys, in insert mode
			- First, confirm the dictation app is up:
				- ~~~bash
				  omarchy default dictation
				  superwhisper status | grep -o '"ready":[a-z]*'
				  ~~~
			- You will see `superwhisper` and `"ready":true`. [[Superwhisper]] is the dictation app Omarchy chose: it runs in the background, records the microphone through PipeWire when you hold its key, and sends the recording to its [[Speech-to-Text]] model. Here that model runs on Superwhisper's servers, its cloud backend; an offline backend would run a downloaded model on this machine instead.
			- Open a scratch file:
				- ~~~bash
				  nvim /tmp/dictation-practice.md
				  ~~~
			- Press `i` to enter insert mode. Now hold Right Alt ([[⌥]], the right-hand one), say *This sentence came from my voice.*, and let go.
			- Within a second the sentence appears at the cursor. What carried it there:
				- [[Hyprland]], the program that draws Omarchy's windows, saw Right Alt before Ghostty or Neovim could, because Omarchy binds it as a global key that runs `omarchy-dictation start` on press and `omarchy-dictation stop` on release. The binding is in `/usr/share/omarchy/default/hypr/bindings/dictation.lua`; how bindings work is in the [Hyprland wiki · Binds](https://wiki.hypr.land/configuring/core/binds/).
				- Superwhisper handed the transcribed text to [[Fcitx5]], the input method that Omarchy runs for typing other languages. Fcitx5 committed it into Ghostty, and Ghostty passed it through [[tmux]] to Neovim as if you had typed it.
			- Press `o` for a new line in insert mode, then press `Alt+Space` ([[⌥]] + [[Key/Space]]), say *And this one came hands free.*, and press `Alt+Space` again. The same relay ran; only the key changed from hold to toggle.
			- Press `Escape` ([[⎋]]) once the text is there, and not before: the text lands a few hundred milliseconds after you stop.
			- In a second terminal, run `superwhisper read`. Notice `"route":"fcitx5"` in its output: that is the path you just watched.
		- ### 5. Dictate with `<leader>v`, in normal mode
			- Still in normal mode, press `o` and then `Escape` to put the cursor on an empty line.
			- Press `<leader>v` ([[Key/Space]], [[Key/V]]). You will see a notification: *Recording; <leader>v again to insert*.
			- Say *This sentence never left normal mode.*, then press `<leader>v` again.
			- The sentence appears after the cursor, and Neovim is still in normal mode. This time a different relay ran:
				- Neovim started the same `ffmpeg` command as step 2, without `-t 3`; the second press stopped it.
				- Neovim gave the file to `superwhisper transcribe`, which returns text without typing it into any window, and inserted that text through Neovim's API. No keystrokes reached Neovim, so none of the words could run as commands.
			- The code is `~/.config/nvim/lua/config/dictate.lua`, from [codekiln/dotfiles#757 · Dictate into LazyVim with <leader>v through Superwhisper](https://github.com/codekiln/dotfiles/pull/757); [codekiln/dotfiles#808 · Record LazyVim dictation with mise's ffmpeg on every platform](https://github.com/codekiln/dotfiles/pull/808) moved its recording to mise's ffmpeg.
			- Save with `:w` if you want to keep your three sentences.
	- ## When nothing appears
		- Work along the relay from the start; the first check that fails is where the problem is.
		- | Check                                                                                   | Healthy                          | If not                                                                                                       |
		  |-----------------------------------------------------------------------------------------|----------------------------------|--------------------------------------------------------------------------------------------------------------|
		  | `wpctl status`                                                                          | the microphone has the `*`        | Switch the H5 on in audio-interface mode, or pick it with `wpctl set-default <id>`                           |
		  | `pactl get-source-mute @DEFAULT_SOURCE@`                                                | `Mute: no`                       | `pactl set-source-mute @DEFAULT_SOURCE@ 0`                                                                   |
		  | steps 2 and 3                                                                           | you hear yourself; `max_volume` above −20 dB | Turn up the H5's input knob                                                                      |
		  | `superwhisper status`                                                                    | `"ready":true` in its output     | `journalctl --user -u superwhisper -n 100`, then `systemctl --user restart superwhisper`                    |
		  | `superwhisper read`                                                                     | your words, no `warning`         | `"No speech detected"` means Superwhisper heard silence: go back to steps 1–3                                |
		  | `omarchy default dictation`                                                             | `superwhisper`                   | Omarchy binds Right Alt and `Alt+Space` only for an installed backend                                        |
		- Words ran as Vim commands instead of appearing? Neovim was in normal mode when Omarchy's key typed them. Press `u` until they are undone, and use `<leader>v` or press `i` first.
		- `<leader>v` said *ffmpeg is not on PATH*? Run `mise install conda:ffmpeg`.
		- `superwhisper doctor` shows `ERROR desktop Python bindings: No module named 'gi'`? Your shell's `python3` is mise's, which lacks the GTK bindings that the system's `/usr/bin/python3` has. Run `PATH=/usr/bin:$PATH superwhisper doctor` to check Superwhisper itself; on [[2026-12-20 Sun]] that reported every check OK.
		- More symptoms, such as a line break choosing a completion or the first words being cut off: [[Omarchy/How-To/Dictate-With-Superwhisper]].
	- ## What You've Learned
		- You found the default microphone in PipeWire, recorded it with ffmpeg, heard it and read its levels.
		- You dictated into insert mode through Omarchy's keys, Hyprland, Superwhisper and Fcitx5, and into normal mode through `<leader>v`, which skips the keystrokes.
		- Practice next: dictate a commit message or a journal block. Use [[Omarchy/How-To/Dictate-With-Superwhisper]] as the quick reference for the keys, [[LazyVim/Q/How-do-I-dictate-into-LazyVim]] for why each path behaves as it does, and [[LazyVim/Report/26/12/Dictating-Into-Neovim-on-Omarchy-Wayland-Ghostty-tmux-Fcitx5-and-Local-Speech-Recognition]] for the alternatives to Superwhisper.
