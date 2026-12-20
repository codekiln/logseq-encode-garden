logseq-entity:: [[Logseq/Entity/Term]]

- # Speech-to-Text
	- Turning recorded speech into written text; also called speech recognition, automatic speech recognition (ASR) or STT. Dictation is speech-to-text whose text lands where you were typing.
	- Two parts do the work:
		- The **model**: a neural network trained on speech that maps audio to words, such as OpenAI's Whisper, NVIDIA's Parakeet or Cohere Transcribe.
		- The **backend**: where the model runs. A cloud backend uploads the audio to a provider's servers and gets text back; an offline backend runs a downloaded model on the machine, so the audio never leaves it.
	- [[Superwhisper]] on [[Omarchy]] offers both, per [Superwhisper's models page](https://superwhisper.com/models). On [[2026-12-20 Sun]] `superwhisper status` reported the cloud backend, with `sv-1` for recognition and `sl-1` for clean-up and tone, while `superwhisper models show` listed the offline models, Parakeet TDT 0.6B v3 and Cohere Transcribe, as `missing`.
	- See [[Tool/Dictation]] for dictation apps.
