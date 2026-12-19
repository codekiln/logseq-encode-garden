logseq-entity:: [[Logseq/Entity/ChatGPT/Deep-Research/Report]]
cgpt-link:: https://chatgpt.com/c/6b2672b3-7784-83e9-9cdc-8b2bcb7e26c2
date-created:: [[2026-12-19 Sat]]
see-also:: [[LazyVim/Q/How-do-I-dictate-into-LazyVim]], [[Tool/Dictation]]

- # Dictating into Neovim on Omarchy: Wayland, Ghostty, tmux, Fcitx5, and Local Speech Recognition
	- ## Bottom line
		- For this exact stack—Omarchy/Arch, Hyprland 0.57, native Wayland Ghostty 1.4, tmux, LazyVim/Neovim 0.13, Fcitx5 already running—the strongest architecture is **system-wide dictation that commits or pastes complete text into the already-focused Ghostty window**, rather than a Neovim-specific transcription plugin.
		- The best first choice is therefore the **Superwhisper Linux installation you already have**, preferably using its Fcitx5 text-commit path when that is reliable in Ghostty, with clipboard/bracketed-paste delivery as the fallback. Superwhisper's Linux implementation was explicitly built for Wayland, Arch/Omarchy, systemd, terminal workflows, local models, and focused-window insertion; Omarchy itself now integrates it with global shortcuts. [^1]
		- The strongest open-source alternative is **Voxtype 1.3.2**, especially interesting on Hyprland because its November 2026 release added a Hyprland-native paste driver that uses the compositor's real keymap and avoids `/dev/uinput`; its engine choices now include local Cohere, Parakeet, Whisper and several ONNX models. [^2] **hyprwhspr** is a close third and is more configurable than Superwhisper, with Arch packages, local Cohere/Parakeet/Whisper/Qwen backends and `wtype`/clipboard integration. [^3]
		- For Neovim specifically, **direct buffer insertion via Lua/API is technically cleaner than terminal key simulation**, because it completely bypasses terminal mode interpretation, tmux, autopairs, completion triggering, and Wayland injection. The tradeoff is ecosystem maturity: the current Neovim STT plugins are comparatively small projects and generally expose Whisper rather than the faster Parakeet/Cohere stack you already have. `whisper.nvim` uses `whisper.cpp`; `vocal.nvim` uses local `openai-whisper` or the OpenAI API; `gp.nvim`'s `GpWhisper` is still tied to the OpenAI transcription endpoint by default; and `murmur.nvim` is a tiny offline whisper.cpp-server fork. [^4]
		- My ranking for your machine is:
		- **1** **Superwhisper 1.4.1, Fcitx text commit; clipboard fallback**
			- **Why:** Already installed; designed specifically for Omarchy/Wayland; local Cohere/Parakeet; no Neovim plugin dependency
		- **2** **Voxtype 1.3.2, local Cohere/Parakeet, Hyprland/paste output**
			- **Why:** Best open-source fit; actively developed; strong Hyprland integration; multiple fast local engines
		- **3** **hyprwhspr, local Cohere/Parakeet**
			- **Why:** Excellent local/open solution, broad configurability, AUR-native
		- **4** **A tiny custom Neovim integration around an external local transcriber**
			- **Why:** Architecturally cleanest inside Neovim; worth doing if you want deterministic buffer insertion
		- **5** **Fcitx-native Vinput**
			- **Why:** Elegant commit path and local sherpa-onnx, but duplicates functionality you already have
		- **6** **vocal.nvim / whisper.nvim**
			- **Why:** Good editor-local experiments; slower or narrower model ecosystem
		- **7** **nerd-dictation**
			- **Why:** Stable and hackable, but Vosk is now materially behind newer ASR options
		- **8** **gp.nvim `GpWhisper`**
			- **Why:** Convenient if you already use gp.nvim, but default speech path requires OpenAI API/cloud
		- **9** **IBus speech engines**
			- **Why:** Valid technology but a poor architectural fit while Fcitx5 is already your session IM
	- ## System-wide Wayland dictation
		- ### Superwhisper for Linux
			- Superwhisper launched its native Linux application on November 3, 2026, explicitly supporting Omarchy, Arch, CachyOS, Debian, Ubuntu, Fedora and openSUSE on Wayland. Its documentation describes local or cloud processing, CLI/TUI configuration, and delivery to whichever application currently has focus; the Linux page advertises “hold to talk, release to paste” and gives Omarchy/Hyprland first-class support. [^1] Omarchy's own integration uses F9 push-to-talk or `Super+Ctrl+X` toggle recording and says the result is sent to the active terminal, editor or browser. [^6]
			- For your installed **superwhisper-bin 1.4.1**, the important distinction is between its **Fcitx text-commit** delivery path and its **clipboard/auto-paste** path. Fcitx's public API defines `InputContext::commitString()` precisely as “commit a string to the client”; that is semantically much closer to an IME composition commit than to replaying individual physical keystrokes. [^7] On native Wayland, Fcitx recommends allowing GTK applications to use Wayland `text-input-v3` rather than forcing `GTK_IM_MODULE=fcitx`; Fcitx's own Wayland guide says that for GTK Wayland applications the ideal configuration is **not** to set `GTK_IM_MODULE`. [^8]
			- That matters for Ghostty. Ghostty has tested both Fcitx and IBus under Wayland since its 1.1 release, and Ghostty 1.4.0, released October 27, 2026, specifically fixed Wayland IME candidate-window placement. [^9] There was nevertheless a Ghostty 1.3.1/Fcitx5 report where native text commits were lost when `GTK_IM_MODULE=fcitx`; unsetting that variable and letting GTK use Wayland `text-input-v3` was the reported workaround. [^10] With Ghostty 1.4 this particular issue may already be improved, but it is exactly the sort of environment detail worth verifying locally.
			- Superwhisper's local model story is particularly strong. Its current model documentation distinguishes cloud transcription, where audio is sent through Superwhisper's proxy, from on-device models where audio stays local. Current local choices include Cohere Transcribe, Parakeet V2/V3 and Whisper variants. [^11] Superwhisper added local Cohere Transcribe in July 2026 and states that it runs fully offline; in December 2026 it also added Cohere Transcribe 2 and Nano locally. [^12] Thus your Offline/Cohere and Offline Lite/Parakeet modes are fundamentally better privacy choices than Cloud mode.
			- For coding dictation I would favor **Cohere local when accuracy matters and Parakeet when turnaround matters**, subject to your hardware. Superwhisper's own benchmark data currently puts Parakeet V3 around 10.7% macro WER and reports extremely fast completion on the Apple hardware it benchmarks; those exact timings do **not** transfer directly to Linux x86/Vulkan/CPU, so treat the latency ordering, not the milliseconds, as the useful signal. [^13] Cohere's original Transcribe integration was promoted by Superwhisper as a 2B local model with high accuracy and vocabulary support. [^12]
			- Punctuation and sentence cleanup depend partly on the selected Superwhisper mode rather than ASR alone. Superwhisper distinguishes raw transcription from language-model cleanup, and its current model documentation describes modes that can rewrite or reshape transcripts. [^11] For programming, I would configure a dedicated mode that does **minimal rewriting**: preserve literal identifiers, punctuation words where possible, and line breaks rather than allowing prose-oriented cleanup.
			- **Latency:** potentially the lowest-effort path because the service and model can remain resident; local Cohere/Parakeet avoid network round trips. Superwhisper specifically changed Cohere loading so it begins preloading when recording starts to improve short-dictation cold starts. [^16]
			- **Privacy:** local modes stay on-device; Cloud does not. [^11]
			- **Insertion:** Fcitx commit is preferable for ordinary textual insertion; bracketed clipboard paste is preferable when you want Neovim to treat an entire transcript atomically.
			- **Fit:** excellent.
		- ### Voxtype
			- Voxtype is currently one of the most compelling open-source alternatives. Its README describes it as local-by-default Linux voice typing with push-to-talk and lists Whisper via `whisper.cpp` plus ONNX Parakeet, Moonshine, SenseVoice, Paraformer, Dolphin and Omnilingual engines. [^17] Its current **v1.3.2**, released November 28, 2026, is actively addressing Omarchy and Hyprland behavior. [^18]
			- The most interesting feature for your setup landed in the 1.3.2 series: on Hyprland it can use the compositor itself as an output driver:
			- ~~~toml
			  [output]
			  mode = "paste"
			  driver_order = ["hyprland", "wtype"]
			  ~~~
			- The release notes say this path is paste-only, opt-in, works with Hyprland's Lua dispatch introduced in 0.55 and later, and uses the real keymap without requiring uinput access. Your Hyprland 0.57 therefore falls squarely inside that supported generation. [^2]
			- Its ordinary Wayland fallback is `wtype`, and its troubleshooting documentation recommends `wtype` for Hyprland. [^20] If that fails, Voxtype can fall through dotool, ydotool and clipboard depending on configuration. [^17]
			- Voxtype also improved Whisper latency in 1.3.2 by retaining a Whisper state between dictations. Its release notes report that repeated state allocation had cost one contributor about 0.83 seconds per dictation on an RTX 3080; the current version keeps that state resident unless GPU isolation is enabled. [^2] That is a concrete reason to prefer a resident service over launching `whisper.cpp` afresh from a shell mapping.
			- **Arch setup:** install its Arch/AUR package or release artifact, run setup, select Cohere/Parakeet/Whisper, then bind `voxtype record start` and `voxtype record stop` or `toggle` in Hyprland. The project recommends compositor-controlled push-to-talk because Hyprland supports press/release bindings. [^17]
			- **Latency:** excellent with Cohere/Parakeet; Whisper is improved by persistent state.
			- **Privacy:** local engines are fully local; optional remote engines change that.
			- **Punctuation:** Voxtype explicitly supports post-processing and spoken punctuation. [^22]
			- **Fit:** excellent, especially if you ever want to replace proprietary Superwhisper without losing the Omarchy-native feel.
		- ### hyprwhspr
			- `hyprwhspr` is another actively developed Wayland-first tool. Its README describes local Cohere, Parakeet, Whisper and Qwen3-ASR backends, optional cloud APIs, in-memory models, long-form mode, translation, vocabulary overrides and automatic paste. [^23] Arch installation is straightforward:
			- ~~~sh
			  yay -S hyprwhspr
			  hyprwhspr setup
			  ~~~
			- The project requires `wl-clipboard` and `wtype` under Wayland; its setup tool configures the system and its JSON configuration lives at `~/.config/hyprwhspr/config.json`. [^24]
			- This gives you essentially the same architectural pattern as Superwhisper: a resident desktop service, compositor-level keybind, local ASR and focused-window insertion. The advantage is transparency and backend flexibility; the disadvantage is more moving pieces and Python/runtime packaging compared with Superwhisper or Voxtype.
			- Its release history in 2026 shows ongoing work around ydotool fallback and output reliability. [^25] A reported GNOME issue illustrates why Hyprland is the easier target: when compositor virtual-keyboard behavior is unavailable, the application may need to fall back through simulated key chords or clipboard delivery. [^26]
			- **Latency:** potentially excellent because models are kept resident.
			- **Privacy:** fully offline for local engines.
			- **Punctuation:** depends on backend/post-processing; prompts and word overrides are supported.
			- **Fit:** excellent, though slightly more operational complexity than your existing Superwhisper install.
		- ### nerd-dictation and generic Whisper injection
			- `nerd-dictation` remains a useful minimal baseline. It is a single Python program around **Vosk**, has no persistent daemon by default, and can output to stdout or inject with `wtype`, `ydotool`, `dotool` or X11 `xdotool`. [^27] This makes it unusually hackable:
			- ~~~sh
			  nerd-dictation begin \
			    --vosk-model-dir ~/.local/share/vosk/model \
			    --simulate-input-tool WTYPE
			  
			  nerd-dictation end
			  ~~~
			- Its main weakness in 2026 is not integration but recognition quality: it remains fundamentally Vosk-based, whereas most newer projects have moved to Whisper, Parakeet, Cohere, SenseVoice or Qwen. There is an open 2026 request to support Moonshine, confirming that alternate-model support is not yet its architecture. [^28]
			- For a custom Whisper tool, `wtype` is the simplest Hyprland-native output sink. It implements the Wayland `virtual-keyboard` protocol and supports arbitrary Unicode plus configurable key delays. [^29] A pipeline can therefore be as simple conceptually as:
			- ~~~sh
			  transcriber... | wtype -
			  ~~~
			- but simulated typing is not the same thing as paste and will interact with Neovim one character at a time.
			- `ydotool` and `dotool` operate at a lower layer. `ydotoold` creates a persistent Linux `uinput` virtual input device, so it works independently of Wayland protocols, but it requires `/dev/uinput` access. [^30] `dotool` uses the same kernel `uinput` approach and supports keyboard layouts, again requiring permission to `/dev/uinput`. [^31] This broad compatibility comes at a security cost: granting a user process uinput access weakens the isolation Wayland normally gives against arbitrary synthetic input. Voxtype deliberately prefers compositor-native output where possible for exactly this reason. [^17]
			- A newer `dictate` project demonstrates another viable custom architecture: `whisper-stream` records through SDL2, streams text to a Go process, and sends output to stdout, file or `wtype`; its documented balanced profile produces updates roughly every 2.5 seconds. [^32] It is attractive for terminal experimentation, but for your use case Parakeet/Cohere services are likely a better latency/accuracy trade than `whisper-stream`.
		- ### Fcitx5 and IBus speech engines
			- Because Fcitx5 is already part of your session, **a native Fcitx addon is theoretically the most direct system-wide path**: ASR → Fcitx `commitString()` → Ghostty's Wayland text input → terminal PTY. [^7]
			- The most substantial current candidate is **Vinput**, now hosted under `vinput-universe/vinput`. It supports Fcitx5, Fcitx4 and IBus frontends, with a full package providing local `sherpa-onnx` recognition and a lite package for cloud ASR. Arch packages are available, and after installation the daemon is started with:
			- ~~~sh
			  systemctl --user enable --now vinput-daemon.service
			  fcitx5 -r
			  ~~~
			- Fcitx then loads its Vinput addon and exposes its keys in Fcitx Configuration. [^34]
			- This is a very clean architecture, but it does not buy much over Superwhisper for you unless you specifically prefer the speech engine to be an input-method component. Its local models are sherpa-onnx rather than the Cohere/Parakeet implementation you already have.
			- `fcitx5-voice-input` is another native addon, but its current documented engines are OpenAI-compatible, Volcengine and Mistral services; its README explicitly says local ASR **could be added** through its engine interface rather than claiming it exists today. It also stores API keys in plaintext Fcitx config files. [^35] That makes it unattractive relative to Vinput or Superwhisper for a privacy-conscious local setup.
			- `Nextalk` is an interesting fully local Fcitx alternative using sherpa-onnx SenseVoice or Zipformer, with PipeWire/PulseAudio capture and Fcitx commits. Its project claims a sub-20-ms *commit-path* latency—not whole speech-recognition latency—and supports automatic punctuation with SenseVoice. [^36] It appears especially optimized for Chinese/bilingual usage, so it is less compelling for an English coding workflow than Cohere/Parakeet.
			- IBus has also become much stronger. The established **IBus Speech To Text** project uses Vosk and supports configurable spoken punctuation and formatting; Fedora's 2026 work added `pywhispercpp` as an alternate backend in version 0.7.0. [^37] `ibus-voice` is newer and supports local and remote backends; its July 19, 2026 release moved its local default to Qwen3-ASR 0.6B INT8, and earlier releases added streaming preedit. [^38]
			- These are technically sound but **not recommended for this machine** because replacing a working Fcitx5 Wayland environment with IBus solely for dictation creates more integration risk than benefit.
	- ## Neovim-native transcription
		- The major advantage of an editor plugin is that **the transcript can be inserted with Neovim APIs instead of pretending to be keyboard input**. This means normal mode versus insert mode becomes an implementation decision rather than an accident of the focused TUI.
		- ### whisper.nvim
			- Avi-D-coder's `whisper.nvim` is currently the most straightforward editor-local solution. It uses `whisper.cpp`/`whisper-stream`, supports normal, visual and insert modes, and inserts results at the cursor. Its default loop records continuously, processes every 20 seconds, and lets `<Space>` manually request insertion; the README recommends 5-second or 3-second steps for more interactive use. [^4]
			- A LazyVim spec can look like:
			- ~~~lua
			  return {
			    {
			      "Avi-D-coder/whisper.nvim",
			      opts = {
			        model = "small.en",
			        keybind = "<leader>vd",
			        manual_trigger_key = "<leader>vi",
			        step_ms = 3000,
			        length_ms = 5000,
			        language = "en",
			      },
			      keys = {
			        { "<leader>vd", mode = { "n", "i", "v" }, desc = "Dictate" },
			      },
			    },
			  }
			  ~~~
			- This is fully local and private. [^4] Its main drawback is its backend: you are abandoning your already-installed Cohere/Parakeet stack for Whisper, and `whisper-stream`'s continuously refining output is more complicated than one-shot dictation.
		- ### vocal.nvim
			- `vocal.nvim` records directly from Neovim using SoX, then either sends audio to the OpenAI API or invokes local `openai-whisper`. Its README specifies Neovim 0.11+, SoX, and `python-openai-whisper` for the local path; local is currently the default on Linux, while the API backend is explicitly described as still having issues. [^41]
			- On Arch:
			- ~~~sh
			  sudo pacman -S sox python-openai-whisper
			  ~~~
			- and the plugin spec is essentially:
			- ~~~lua
			  return {
			    {
			      "kyza-builds/vocal.nvim",
			      dependencies = { "nvim-lua/plenary.nvim" },
			      opts = {},
			      keys = {
			        { "<leader>vd", "<cmd>Vocal<cr>", mode = { "n", "i", "v" }, desc = "Dictate" },
			      },
			    },
			  }
			  ~~~
			- This produces a cleaner one-shot interaction than streaming `whisper.nvim`, and because the plugin inserts into the buffer directly, autopairs and terminal paste semantics are largely irrelevant. The cost is Python Whisper startup/model overhead and a relatively small plugin ecosystem.
		- ### gp.nvim
			- `gp.nvim` has unusually polished speech commands: `:GpWhisper` replaces the current line, range or visual selection; related commands dictate prompts for rewrite/append/prepend operations. [^42]
			- However, its speech implementation is **not local by default**. Current configuration points `whisper.endpoint` at:
			- ~~~text
			  https://api.openai.com/v1/audio/transcriptions
			  ~~~
			- and its README requires an OpenAI API key. [^43] The fact that gp.nvim can use Ollama or other providers for text generation does not make its Whisper path local; there has been an open issue specifically about customizing the speech endpoint/key independently. [^44]
			- Thus it is useful if you already use gp.nvim and do not mind sending audio to OpenAI, but it is inferior to your current local Superwhisper setup for plain dictation.
		- ### murmur.nvim, vox.nvim and the upstream whisper.cpp example
			- `murmur.nvim` is a stripped-down gp.nvim fork that removes third-party API dependencies and sends recorded audio to a locally running `whisper.cpp` server. On Linux it can record with `arecord` or SoX and inserts text directly at the cursor or replaces a visual selection. [^45] The architecture is good; the project is tiny, so I would treat it as reference code rather than infrastructure you want to depend on.
			- `vox.nvim` similarly records and invokes local `openai-whisper`; its repository currently contains only a small number of commits and depends on Python Whisper. [^46] It offers no compelling advantage over `vocal.nvim`.
			- The original `whisper.cpp` repository itself contains a `whisper.nvim` example. It runs `stream`, captures output through a temporary file, and inserts it into Neovim; its README explicitly calls the implementation “tedious and hacky”. [^47] It is valuable primarily as an architectural demonstration.
			- No mature Neovim plugin I found currently gives you a first-class **Parakeet or Cohere local backend** comparable to Superwhisper, Voxtype or hyprwhspr. That is the main reason I would not move speech recognition into Neovim itself yet.
	- ## What actually happens through Ghostty and tmux
		- There are three materially different input paths.
		- ### Fcitx commit
			- The conceptual route is:
			- ~~~text
			  microphone
			    → Superwhisper
			    → Fcitx5 commitString()
			    → Wayland text-input / GTK
			    → Ghostty
			    → terminal PTY
			    → tmux client
			    → active pane PTY
			    → Neovim TUI input
			  ~~~
			- Fcitx `commitString()` sends text to the client as committed input rather than generating a hardware key event. [^7] Ghostty then represents that committed terminal input as bytes on the terminal's PTY. From tmux's perspective those bytes are simply terminal input and are forwarded to the active pane/application.
			- This is why **Neovim mode still matters**. The terminal has no knowledge that you “intended to insert prose.” If Neovim is in Insert mode, ordinary characters become inserted text. In Normal mode they are interpreted as commands: `d`, `w`, `x`, digits, punctuation, and so on can edit or navigate instead of appearing in the buffer. Consequently, system-wide typing/commit dictation should always enter Insert mode before delivery.
		- ### Simulated keyboard input
			- With `wtype`, the pipeline starts one level lower:
			- ~~~text
			  transcriber
			    → Wayland virtual-keyboard events
			    → Hyprland
			    → focused Ghostty surface
			    → terminal key encoding
			    → tmux
			    → Neovim
			  ~~~
			- `wtype` explicitly implements Wayland's virtual-keyboard protocol and generates character/key events. [^29] `ydotool` and `dotool` instead emulate a Linux input device with `uinput`, so Hyprland sees something closer to a physical keyboard. [^30]
			- This means every dictated character passes through Neovim's normal Insert-mode event machinery. That has consequences for LazyVim.
			- LazyVim currently ships `blink.cmp` as its default completion engine, and its configuration enables completion during `InsertEnter`; current LazyVim configuration also enables blink's auto-bracket handling. [^49] `blink.cmp` can automatically open its menu when keyword characters are typed. [^50] LazyVim also includes `mini.pairs` in its coding stack. [^51]
			- Therefore a simulated transcript such as:
			- ~~~text
			  call foo(bar)
			  ~~~
			- is not necessarily equivalent to inserting that string atomically. Individual `(`, `"`, `'`, `[` and other characters may trigger pairing logic; rapidly typed identifiers can trigger completion menus; and an Enter sent as a physical key can interact with whatever completion-key behavior you configured.
			- This is the main reason **simulated typing is my least preferred delivery mode for Neovim**.
		- ### Clipboard plus bracketed paste
			- Terminal clipboard paste is materially safer. Neovim's own documentation explains that terminal pastes use **bracketed paste** when supported, allowing the TUI to distinguish pasted text from normal typed input; Neovim's TUI handles this automatically. [^52] tmux also understands bracketed paste and has explicit support for forwarding bracketed-paste delimiters when the downstream application has requested that mode. [^53]
			- The path becomes:
			- ~~~text
			  transcriber
			    → wl-copy / clipboard
			    → terminal Paste action
			    → ESC[200~ text ESC[201~
			    → tmux
			    → Neovim bracketed-paste handler
			    → nvim_paste()
			  ~~~
			- Neovim documents paste as a distinct concept from clipboard access: terminal paste gives the editor a stream of pasted text rather than normal keyboard activity. [^52] Newlines are preserved as line breaks, and large pastes are handled specially. [^55]
			- For dictation this is exactly what you want: **one transcript, one paste operation**, rather than hundreds of simulated keystrokes. It also substantially reduces interaction with autopairs and completion because the text is recognized as pasted data rather than a normal keystroke sequence.
			- The remaining risk is *focus timing*: an auto-paste tool transcribes asynchronously, and if you change focus before transcription finishes, it may paste into the newly focused application. Superwhisper users have specifically reported this class of surprise with automatic result pasting. [^56] That argues for short push-to-talk utterances and either immediate delivery or an explicit “paste last transcription” action.
	- ## A LazyVim workflow I would actually use
		- For the existing Superwhisper installation, I would **not** install another ASR stack. I would give dictation its own Hyprland or Neovim-assisted workflow.
		- The simplest global pattern is:
		- ~~~text
		  press dictation key
		  → ensure Neovim is in Insert mode
		  → record
		  → release
		  → Fcitx commit or bracketed paste
		  → remain in Insert mode
		  ~~~
		- If the Superwhisper hotkey is global and handled by Hyprland, use a two-key mental model: `i` then F9. That is surprisingly robust because there is no editor plugin to fail.
		- If you want one Neovim mapping, use Neovim merely to establish the correct editing state and invoke the external service rather than asking it to do transcription itself. Conceptually:
		- ~~~lua
		  vim.keymap.set("n", "<leader>vd", function()
		    vim.cmd.startinsert()
		    -- invoke Superwhisper's recording toggle here
		  end, { desc = "Start voice dictation" })
		  ~~~
		- and an Insert-mode mapping can stop it:
		- ~~~lua
		  vim.keymap.set("i", "<leader>vd", function()
		    -- invoke Superwhisper stop/toggle here
		  end, { desc = "Stop voice dictation" })
		  ~~~
		- I would bind the exact CLI command only after confirming the command names exposed by **your 1.4.1 Linux build**, because Superwhisper's public CLI documentation currently emphasizes transcript search/export/stats/vocabulary rather than guaranteeing that the macOS/Windows/Linux recording-control surface is identical across releases. [^57] Omarchy's supported global recording shortcuts are better-grounded today. [^6]
		- For clipboard delivery, I would prefer the following behavioral contract:
		- ~~~text
		  dictate
		  → transcript stored in clipboard
		  → optional auto-paste if Ghostty still has focus
		  → otherwise manual terminal paste
		  ~~~
		- That gives you recovery when focus changes and makes multiline transcripts safe.
		- For **code**, I would keep utterances at the semantic level rather than trying to dictate every symbol. For example:
		- ~~~text
		  "Add a comment explaining that this cache is process local."
		  "Write a TODO saying that this needs cancellation handling."
		  "Create three bullet points: latency, privacy, reliability."
		  ~~~
		- ASR models are much better at prose than at raw symbolic Python. For identifiers and punctuation-heavy expressions, keyboard input remains faster unless the dictation product has a strong coding-oriented postprocessor.
		- For **Markdown/Logseq/prose**, direct dictation is a much better match. A complete multiline transcript delivered through bracketed paste is particularly well aligned with Neovim.
		- For a plugin-only experiment, `vocal.nvim` is the one I would test first because its interaction is naturally one-shot:
		- ~~~lua
		  return {
		    {
		      "kyza-builds/vocal.nvim",
		      dependencies = { "nvim-lua/plenary.nvim" },
		      opts = {
		        local_model = true,
		      },
		      keys = {
		        {
		          "<leader>vd",
		          "<cmd>Vocal<cr>",
		          mode = { "n", "i", "v" },
		          desc = "Voice dictate",
		        },
		      },
		    },
		  }
		  ~~~
		- Its local implementation uses Python OpenAI Whisper rather than your preferred Cohere/Parakeet engines, however. [^41] A more interesting longer-term project would be a ~100-line LazyVim plugin that records through PipeWire/SoX, invokes **parakeet.cpp** or a local Voxtype/Superwhisper service, and inserts the returned string with `nvim_paste()` or `nvim_buf_set_text()`. `parakeet.cpp` now exposes a native C++/GGUF implementation of NVIDIA Parakeet and supports CPU and GPU backends without Python. [^59] That would combine the direct-buffer semantics of a Neovim plugin with the model performance of the modern system-wide tools.
		- tmux popups do not fundamentally change the Wayland focus model. A `display-popup` is a **tmux floating pane**, not a new Wayland window; tmux's source literally describes `display-popup` as creating a floating pane. [^60] Ghostty therefore remains the Wayland-focused surface while the popup is active. Input arriving at Ghostty is subsequently routed by tmux to the interactive popup instead of the underlying Neovim pane. A dictation that finishes while an fzf/lazygit/tmux popup owns tmux input can consequently land in the popup. tmux has had popup-specific input edge cases, including a 2026 bug involving blocking `run-shell`; `display-popup -E` itself remained interactive in that case. [^61] The practical rule is: **do not launch a tmux popup between starting dictation and receiving its transcript**.
	- ## Ranked recommendation and machine-specific checks
		- **First: keep Superwhisper.** It already solves the expensive pieces—PipeWire capture, local Cohere/Parakeet inference, resident model lifecycle, Hyprland shortcuts and system-wide output. For Neovim, use **Fcitx commit if it behaves correctly**, because it is the most direct text-input path. If you observe odd completion/autopair behavior or multiline problems, switch the Superwhisper mode to **clipboard/auto-paste** and let Ghostty/tmux/Neovim's bracketed-paste path carry the transcript atomically. Ghostty 1.4 and Neovim both have the necessary IME/paste infrastructure. [^62]
		- **Second: test Voxtype 1.3.2 alongside it.** Use a local Cohere or Parakeet engine and:
		- ~~~toml
		  [output]
		  mode = "paste"
		  driver_order = ["hyprland", "wtype"]
		  ~~~
		- That is unusually well matched to Hyprland 0.57 because the current release explicitly supports Hyprland 0.55+ and avoids uinput for its compositor-native path. [^2] If it matches or beats Superwhisper's latency/accuracy on your hardware, it is the strongest open replacement.
		- **Third: try hyprwhspr only if you want more model/backend experimentation.** Its Arch packaging, local engines and Wayland integration are solid, but it does not solve a problem your existing stack currently lacks. [^24]
		- **Fourth: if you want the technically cleanest Neovim experience, build a very small integration rather than adopting a large speech plugin.** Have a service return one finalized transcript, then call `nvim_paste()`/`nvim_buf_set_text()`. This avoids normal-mode accidents, tmux injection, completion menus and autopairs altogether. Neovim's documented paste API is intended for exactly the semantic distinction between “text being pasted” and “keys being typed.” [^52]
		- The claims I would explicitly verify on your machine are:
		- 1. **Whether Superwhisper 1.4.1's Fcitx addon reaches Ghostty through native Wayland `text-input-v3` or the GTK Fcitx module.** Check `echo "$GTK_IM_MODULE"` and `fcitx5-diagnose`. Fcitx currently recommends leaving `GTK_IM_MODULE` unset for native GTK Wayland clients, and Ghostty has had real behavior differences between those paths. [^8]
		- 2. **Whether Fcitx “text commit” causes LazyVim's `TextChangedI`/completion/autopair machinery to behave like typed text or more like an atomic IME commit.** Fcitx and Ghostty document the transport, but I found no authoritative source describing how your exact Neovim 0.13 + blink.cmp + mini.pairs combination reacts to a long Fcitx commit.
		- 3. **Whether Superwhisper's clipboard auto-paste is bracketed all the way through your specific Ghostty 1.4 → tmux version → Neovim 0.13 chain.** All three components support the necessary mechanism, but this is worth checking with a multiline string containing quotes, brackets and tabs. [^52]
		- 4. **Whether Superwhisper 1.4.1 has an undocumented/stable CLI recording start/stop command that you can safely call from a LazyVim mapping.** The public Linux/CLI material establishes global recording and CLI support but does not clearly document a versioned recording-control command for the Linux 1.4.1 build. [^66]
		- 5. **Your actual Cohere-versus-Parakeet latency.** Published benchmark ordering is useful, but hardware-specific numbers, particularly Linux CPU/Vulkan/CUDA performance, cannot safely be inferred from Superwhisper's Apple benchmarks. [^13]
		- 6. **Whether dictated newlines are produced by the ASR/model, its postprocessor, or an output-layer transformation in your selected Superwhisper mode.** That distinction affects Markdown and code much more than ordinary prose.
		- 7. **Whether a blink.cmp menu remains open after an Fcitx commit or auto-paste.** blink's documented trigger behavior makes this plausible, but the exact effect depends on LazyVim and Neovim event ordering. [^50]
		- 8. **What happens if transcription finishes while a tmux popup is active.** The architectural expectation is that the popup receives the terminal input because Ghostty itself never lost Wayland focus, but this is easy to test and worth confirming before relying on auto-paste.
		- 9. **Whether Voxtype's new Hyprland-native output driver behaves correctly with Hyprland 0.57 and your keyboard layout.** Its 1.3.2 release explicitly supports the 0.55+ API, making it highly likely, but 0.57-specific testing should still be local. [^2]
		- 10. **Whether you prefer Fcitx commits or bracketed paste operationally.** For short prose, Fcitx commit is elegant; for long or multiline dictation inside Neovim, bracketed paste has the stronger safety model because Neovim explicitly knows it is receiving pasted text rather than a sequence of commands or keystrokes. [^52]
	- ## Footnotes
		- [^1]: https://superwhisper.com/linux?utm_source=chatgpt.com
		- [^2]: https://github.com/peteonrails/voxtype/releases?utm_source=chatgpt.com
		- [^3]: https://github.com/goodroot/hyprwhspr?utm_source=chatgpt.com
		- [^4]: https://github.com/Avi-D-coder/whisper.nvim
		- [^6]: https://superwhisper.com/blog/omarchy?utm_source=chatgpt.com
		- [^7]: https://github.com/fcitx/fcitx5/blob/master/src/lib/fcitx/inputcontext.h?utm_source=chatgpt.com
		- [^8]: https://fcitx-im.org/wiki/Using_Fcitx_5_on_Wayland/en?utm_source=chatgpt.com
		- [^9]: https://ghostty.org/docs/install/release-notes/1-1-0?utm_source=chatgpt.com
		- [^10]: https://github.com/ghostty-org/ghostty/issues/12679?utm_source=chatgpt.com
		- [^11]: https://superwhisper.com/models?utm_source=chatgpt.com
		- [^12]: https://superwhisper.com/blog/cohere?utm_source=chatgpt.com
		- [^13]: https://superwhisper.com/benchmarks/parakeet-v3?utm_source=chatgpt.com
		- [^16]: https://superwhisper.com/changelog?utm_source=chatgpt.com
		- [^17]: https://github.com/peteonrails/voxtype/blob/dev/README.md?utm_source=chatgpt.com
		- [^18]: https://github.com/peteonrails/voxtype/releases
		- [^20]: https://github.com/peteonrails/voxtype/blob/dev/docs/TROUBLESHOOTING.md?utm_source=chatgpt.com
		- [^22]: https://github.com/peteonrails/voxtype?utm_source=chatgpt.com
		- [^23]: https://github.com/goodroot/hyprwhspr/blob/main/README.md?utm_source=chatgpt.com
		- [^24]: https://github.com/goodroot/hyprwhspr
		- [^25]: https://github.com/goodroot/hyprwhspr/releases?utm_source=chatgpt.com
		- [^26]: https://github.com/goodroot/hyprwhspr/issues/178?utm_source=chatgpt.com
		- [^27]: https://github.com/ideasman42/nerd-dictation?utm_source=chatgpt.com
		- [^28]: https://github.com/ideasman42/nerd-dictation/issues/160?utm_source=chatgpt.com
		- [^29]: https://github.com/atx/wtype/blob/master/README.md?utm_source=chatgpt.com
		- [^30]: https://github.com/ReimuNotMoe/ydotool?utm_source=chatgpt.com
		- [^31]: https://github.com/nick-tgcs/dotool/blob/develop/doc/dotool.1.scd?utm_source=chatgpt.com
		- [^32]: https://github.com/msf/dictate?utm_source=chatgpt.com
		- [^34]: https://github.com/vinput-universe/vinput
		- [^35]: https://github.com/devcxl/fcitx5-voice-input
		- [^36]: https://github.com/gonewx/nextalk?utm_source=chatgpt.com
		- [^37]: https://github.com/PhilippeRo/IBus-Speech-To-Text/blob/main/README.md
		- [^38]: https://github.com/stonega/ibus-voice
		- [^41]: https://github.com/kyza-builds/vocal.nvim
		- [^42]: https://github.com/robitx/gp.nvim?utm_source=chatgpt.com
		- [^43]: https://github.com/Robitx/gp.nvim/blob/main/README.md?utm_source=chatgpt.com
		- [^44]: https://github.com/Robitx/gp.nvim/issues/220?utm_source=chatgpt.com
		- [^45]: https://github.com/jspkay/murmur.nvim?utm_source=chatgpt.com
		- [^46]: https://github.com/I2olanD/vox.nvim?utm_source=chatgpt.com
		- [^47]: https://github.com/ggml-org/whisper.cpp/blob/master/examples/whisper.nvim/README.md?utm_source=chatgpt.com
		- [^49]: https://www.lazyvim.org/news?utm_source=chatgpt.com
		- [^50]: https://cmp.saghen.dev/configuration/completion?utm_source=chatgpt.com
		- [^51]: https://www.lazyvim.org/plugins/coding?utm_source=chatgpt.com
		- [^52]: https://neovim.io/doc/user/provider/?utm_source=chatgpt.com
		- [^53]: https://github.com/tmux/tmux/blob/master/tmux.1?utm_source=chatgpt.com
		- [^55]: https://neovim.io/doc/user/provider.html?utm_source=chatgpt.com
		- [^56]: https://feedback.superwhisper.com/board/p/separate-settings-per-mode?utm_source=chatgpt.com
		- [^57]: https://superwhisper.com/blog/cli-mcp?utm_source=chatgpt.com
		- [^59]: https://github.com/mudler/parakeet.cpp/?utm_source=chatgpt.com
		- [^60]: https://github.com/tmux/tmux/blob/master/cmd-display-menu.c?utm_source=chatgpt.com
		- [^61]: https://github.com/tmux/tmux/issues/5384?utm_source=chatgpt.com
		- [^62]: https://ghostty.org/docs/install/release-notes/1-4-0?pubDate=20261102&amp;utm_source=chatgpt.com
		- [^66]: https://superwhisper.com/blog/linux?utm_source=chatgpt.com
