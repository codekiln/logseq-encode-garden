logseq-entity:: [[Logseq/Entity/Ableton/Trait]]

- # MF Number Pad
	- A MIDI track named `LPP CM2 to MF` carries two Launchpad Custom Modes to the [[Microfreak]], so codekiln can load a MicroFreak preset from the Launchpad: by typing its slot number in [[Launchpad/Custom/Available/3-MF-Number-Pad]], or with a bank pad and a preset pad in [[Launchpad/Custom/Available/2-MF-Presets]].
	- Ableton Trait
	  trait-key:: mf-number-pad
		- Tracks
			- LPP CM2 to MF
			  type:: midi
			  midi-from:: Launchpad Pro MK3 (LPProMK3 MIDI) Ch. 16
			  midi-to:: Arturia MicroFreak (unknown mididevice) Ch. 1
			  monitor:: in
			  arm:: false
			  devices:: MF Number Pad
	- ## How it works
		- Both Custom Modes send on MIDI channel 16 through the `LPProMK3 MIDI` port, and the track hears only that channel. With Monitor set to In, the track passes what it hears while unarmed.
		- Custom Mode 3's pads send notes 60 to 71. [[Ableton/Live/Device/Max/MF-Number-Pad]] collects the typed digits and, on Enter, sends CC 0 for the bank and then a Program Change. It keeps the notes from reaching the MicroFreak.
		- Custom Mode 2's pads send CC 0 and Program Change themselves, and MF Number Pad passes them on unchanged.
		- The track's MIDI To sends everything on channel 1, the channel the MicroFreak listens on.
		- Another track that hears the `LPProMK3 MIDI` port on channel 16 and sends to the MicroFreak plays the pads as notes. A MIDI track with MIDI From `All Ins` and `All Channels` hears it while armed with Monitor `Auto`, and always with Monitor `In`. [[GitP/A/Session/26/11/25-Wed/Set/Track/MF2/MF2-MIDI]] did this while armed on [[2026-12-02 Wed]] ([[Ableton/Live/Experiment/MF-Number-Pad-from-a-Fresh-Clone/Log/26/12/02-Wed]]). Setting such a track's MIDI From to the one port it records, such as the MicroFreak's own, would keep the pads out of it; that hasn't been tried.
		- codekiln loaded presets this way with Custom Mode 3 on [[2026-11-27 Fri]] ([[GitP/A/Log/26/11/27-Fri]]) and with Custom Mode 2 on [[2026-11-28 Sat]] ([[GitP/A/Log/26/11/28-Sat]]).
	- ## Outside the Set
		- [[Launchpad/Custom/Available/3-MF-Number-Pad]] in [[Launchpad/Custom/Slot/3]], and [[Launchpad/Custom/Available/2-MF-Presets]] in [[Launchpad/Custom/Slot/2]].
		- [[Ableton/Live/Device/Max/MF-Number-Pad]] in the User Library at `Presets/MIDI Effects/Max MIDI Effect/MF Number Pad.amxd`. It needs Max 9, which Live 12.4 bundles.
		- Track on for the `Launchpad Pro MK3 (LPProMK3 MIDI)` input in Live's MIDI settings ([[Launchpad/MIDI/Port/LPProMK3 MIDI]]).
		- The MicroFreak listening on MIDI channel 1 ([[Microfreak/UG/17 Ext Gear/06 MIDI Channels]]).
	- ## Sets and templates
		- Checked on [[2026-12-01 Tue]] in the Set files under `assets/Ableton/Project/`.
		- [[GitP/A/Session/26/11/25-Wed/Set]]: meets it with [[GitP/A/Session/26/11/25-Wed/Set/Track/LPP CM2 to MF]].
		- [[GitP/A/Template/LPP-Seq/Set]]: has no `LPP CM2 to MF` track. Its `LPP to MF` track listens to the Launchpad on channel 1 only.
		- [[GitP/A/Template/Pattern A and B/Set]]: has no `LPP CM2 to MF` track.
