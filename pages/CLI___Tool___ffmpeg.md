alias:: [[ffmpeg]]
logseq-entity:: [[Logseq/Entity/Software/Project]]

- # [FFmpeg](https://ffmpeg.org/)
	- Records, converts and streams audio and video. It ships `ffmpeg` and `ffprobe`.
- ## Installation
	- [[My/Dotfiles]] install it on every machine through [[mise]], as `"conda:ffmpeg" = "latest"` in [chezmoi/dot_config/mise/config.toml](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/mise/config.toml). The conda-forge build has prebuilt binaries for macOS and Linux, WSL included.
	- Without the dotfiles: `brew install ffmpeg` on macOS.
- ## Recording the microphone
	- [[LazyVim]]'s `<leader>v` dictation key records with it, then has [[Mac/App/SuperWhisper]] transcribe the file: [chezmoi/dot_config/nvim/lua/config/dictate.lua](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/nvim/lua/config/dictate.lua), from [codekiln/dotfiles#807 · Manage the dictation recorder as a declared dependency on every platform](https://github.com/codekiln/dotfiles/issues/807). See [[Omarchy/How-To/Dictate-With-Superwhisper]].
	- Each platform has its own input device:
		- Linux, WSL included: `ffmpeg -f pulse -i default out.wav` records PulseAudio's default source. On [[Omarchy]], PipeWire serves PulseAudio; on WSL, WSLg does.
		- macOS: `ffmpeg -f avfoundation -i :default out.wav` records the default microphone. macOS asks once for the terminal app's microphone permission.
	- `-ac 1 -ar 16000 -c:a pcm_s16le` makes the 16 kHz mono 16-bit WAV that Superwhisper removes silence from.
	- Stop a recording with SIGINT or `q`. ffmpeg finishes the WAV header first; after SIGINT it exits with 255.
	- `ffmpeg -devices` lists the input devices a build has. On [[2026-12-20 Sun]], mise's ffmpeg 9.1 on Omarchy listed `pulse` and `alsa`.
