logseq-entity:: [[Logseq/Entity/Ableton/Trait]]

- # Commentary
	- An armed audio track named `commentary` records codekiln's microphone, so spoken comments about the sounds land in the Arrangement beside the music they describe. It sits directly after the `buffer` MIDI track.
	- Ableton Trait
	  trait-key:: commentary
		- Tracks
			- commentary
			  type:: audio
			  audio-from:: Ext. In 1/2
			  audio-to:: Main
			  monitor:: auto
			  arm:: true
			  devices:: Multband & Limiter, Voice Enhancer
			  after:: buffer
	- ## Outside the Set
		- Multband & Limiter and Voice Enhancer are racks in Live's Core Library, under Audio Effect Racks › Mixing & Mastering.
		- The microphone on inputs 1/2 of the audio interface.
	- ## Sets and templates
		- Checked on [[2026-12-01 Tue]] in the Set files under `assets/Ableton/Project/`.
		- [[GitP/A/Template/Pattern A and B/Set]]: falls short on the name and the position. [[GitP/A/Template/Pattern A and B/Set/Track/Commentary]] has these settings, but its name starts with a capital C and the Set has no `buffer` track.
		- [[GitP/A/Template/LPP-Seq/Set]]: has no `commentary` track.
		- [[GitP/A/Session/26/11/25-Wed/Set]]: has no `commentary` or `buffer` track. [[GitP/A/Session/26/11/25-Wed/Set/Track/TALK/TALK-AUDIO]] records inputs 1/2, with monitoring off, unarmed and with no devices.
	- ## Related
		- [[GitP/A/Session/26/11/06-Fri/Set/Track/commentary]] has these settings and recorded the afterword of that session.
		- [[Ableton/Live/Idea/Keep-Commentary-in-Live-Sets]] describes a plan to transcribe the track and place a named clip at each topic.
