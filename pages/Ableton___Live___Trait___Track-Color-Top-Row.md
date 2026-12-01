logseq-entity:: [[Logseq/Entity/Ableton/Trait]]

- # Track Color Top Row
	- The top Session row holds one clip on every audio and MIDI track, each in its track's color, and every other Session clip sits in the rows below it. In the Launchpad's [[Launchpad/UI/Mode/1-Session]], the top row of pads then shows each track's color, so codekiln can tell the tracks apart from the Launchpad alone, with the laptop closed. Launching a top-row clip leaves its track playing nothing.
	- Ableton Trait
	  trait-key:: track-color-top-row
		- Clips
			- Audio tracks
			  type:: audio
			  scene:: 1
			  clip-name:: silence
			  sample:: User Library/Samples/Imported/silence.aif
			  length:: 1 beat
			  loop:: true
			  warp:: true
			  color:: same as track
			- MIDI tracks
			  type:: midi
			  scene:: 1
			  notes:: none
			  length:: 1 bar
			  loop:: true
			  color:: same as track
	- Group and return tracks have no clip slots, so the trait covers only audio and MIDI tracks.
	- The row is easiest to read when neighboring tracks have distinct colors ([[Music/Making/Log/26/10/29 Thu - GitP Halloween event prep]]).
	- ## Outside the Set
		- `silence.aif`, one beat of digital silence, in the User Library at `Samples/Imported/silence.aif`.
	- ## Sets and templates
		- Checked on [[2026-12-01 Tue]].
		- [[GitP/A/Session/26/11/25-Wed/Set]]: meets it since [[2026-12-01 Tue]], when a new scene was inserted at the top and every earlier Session clip moved down one row. The top row holds a `silence` clip on TALK-AUDIO, mf1 and MF2-AUDIO, and an empty, unnamed one-bar MIDI clip on TALK-MIDI, MF2-MIDI, LPP2MF, Producer Pal, LPP CM2 to MF, LPP CM8 Lights and LPP CM8 Paint.
		- [[GitP/A/Template/LPP-Seq/Set]]: falls short on `SONOBUS BRIDGE` and `Producer Pal`, which have no top-row clip. Every other audio and MIDI track has a top-row clip named `silence` in its color.
		- [[GitP/A/Template/Pattern A and B/Set]]: has no Session clips.
