date-created:: [[2026-11-22 Sun]]
see-also:: [[GitP/A/Template/Pattern A and B]], [[Launchpad/UI/Mode/5-Sequencer/Track]]
ableton-traits:: [[Ableton/Live/Trait/Arrangement-Controls]], [[Ableton/Live/Trait/Commentary]], [[Ableton/Live/Trait/MF-Number-Pad]], [[Ableton/Live/Trait/Producer-Pal]], [[Ableton/Live/Trait/Track-Color-Top-Row]]

- # LPP Seq
	- A [[GitP/A]] setup for [[Ableton/Live]] 12 in which the four [[Launchpad/UI/Mode/5-Sequencer/Track]]s each play the [[Microfreak]] through their own MIDI track, and each MicroFreak sound is caught as an audio loop beside it. [[Person/codekiln]] built it with [[Ableton/Live/ProducerPal]] on [[2026-11-22 Sun]] and saved it in Live's Templates folder as `GitP-LPP-Seq`.
	- [Live 12 template Set](../assets/.remote/logseq-encode-garden/GitP___A___Template___LPP-Seq___Asset___Set.als)
	- [[GitP/A/Template/LPP-Seq/Set]] — the tracks and routing of the copy kept as a Live project in `assets/Ableton/Project/GitP___A___Template___LPP-Seq/`.
	- ## Tracks
		- Four MIDI and audio pairs, `mf1-MIDI`/`mf1` through `mf4-MIDI`/`mf4`, colored after the sequencer tracks. Each MIDI track takes one Launchpad channel, 1 to 4, and sends it to the MicroFreak on channel 1. Each audio track records the MicroFreak from external input 3 through a Glue Compressor with the "Mastering - Make It Loud" preset and a switched-off Compressor, and outputs to Main. `mf1-MIDI` and `mf1` start armed.
		- A `buffer` MIDI track with no input or output holds spare clips.
		- There are no separate recording tracks. With Arrangement Record on, Live logs each loop an audio track launches, and an armed audio track records the MicroFreak into the Arrangement while it plays no clip. So mf1 to mf4 keep the whole improvisation, including the playing between loops.
			- Leave their monitoring on Auto. On In, a track passes the MicroFreak even when it isn't armed, and nothing records it.
			- The recording tracks `mf1-rec` to `mf4-rec` were removed on [[2026-11-26 Thu]], after [[GitP/A/Log/26/11/25-Wed]] showed they only repeated mf1 to mf4.
		- A `utility` group holds `LPP to MF`, `MF to LPP`, which records the MicroFreak's own MIDI output, and a SonoBus bridge.
		- A `Producer Pal` MIDI track holds the Producer Pal device that lets Claude read and change the Set.
		- Returns A-Reverb and B-Delay. Twelve scenes. The tempo is 58.39 BPM.
		- A Session clip named `silence` on each mf track plays one beat of digital silence, `User Library/Samples/Imported/silence.aif`. Until [[2026-11-29 Sun]] it played a 2.2-second piece of a MicroFreak recording from 2026-09-25.
		- On [[2026-11-29 Sun]] `mise run ableton:template:clean` removed 42 clips hidden in the take lanes of mf1 to mf3, which referenced 17 old recordings. The garden copy and the User Library template `GitP-LPP-Seq.als` now reference only the silence file. The old User Library template is backed up in `~/Documents/ableton/template-backups/2026-11-29/`.
	- ## Traits
		- TODO Map Stop to CC 114 on channel 16, the Stop pad of [[Launchpad/Custom/Available/1-Ableton-Ctrl]], in place of CC 116 on channel 1, to meet [[Ableton/Live/Trait/Arrangement-Controls]].
		- TODO Add a `commentary` audio track directly after `buffer`, to meet [[Ableton/Live/Trait/Commentary]].
		- TODO Add the `LPP CM2 to MF` MIDI track with MF Number Pad on it, to meet [[Ableton/Live/Trait/MF-Number-Pad]].
		- TODO Add a top-row `silence` clip to `SONOBUS BRIDGE` and an empty MIDI clip to `Producer Pal`, each in its track's color, to meet [[Ableton/Live/Trait/Track-Color-Top-Row]]. The `commentary` and `LPP CM2 to MF` tracks need top-row clips too.
		- The `Producer Pal` track meets [[Ableton/Live/Trait/Producer-Pal]].
	- ## Exporting the episode recording
		- Export the Arrangement from Main with File › Export Audio/Video. The sound comes from mf1 to mf4: the loops Live wrote into the Arrangement as they were launched, and the MicroFreak takes recorded between loops, with their volume, pan and send automation. The reverb and delay returns reach Main through the sends.
		- The MIDI tracks pass no audio, so no track needs soloing or muting first.
	- ## Ideas
		- TODO Reserve the top Session row for empty clips in each track's color, so the layout reads from the Launchpad with the laptop lid closed. Record loops in the rows below. From [[Music/Making/Log/26/10/29 Thu - GitP Halloween event prep]].
			- [[Ableton/Live/Trait/Track-Color-Top-Row]]
		- TODO Send the click and cue to headphones on the MacBook and only the audience mix to the Zoom H5, with an aggregate device in Audio MIDI Setup and separate output pairs in Live. From the same log.
	- ## Episodes
		- [[GitP/A/Session/26/11/22-Sun]]
		- [[GitP/A/Session/26/11/23-Mon]]