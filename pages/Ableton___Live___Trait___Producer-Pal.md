logseq-entity:: [[Logseq/Entity/Ableton/Trait]]

- # Producer Pal
	- A MIDI track named `Producer Pal` holds the [[Ableton/Live/ProducerPal]] device, so an AI agent such as Claude Code can read and change the open Set through Producer Pal's MCP server.
	- Ableton Trait
	  trait-key:: producer-pal
		- Tracks
			- Producer Pal
			  type:: midi
			  devices:: Producer_Pal
	- ## Outside the Set
		- Live 12.3 or later.
		- The Producer Pal device in the User Library at `Presets/MIDI Effects/Max MIDI Effect/Producer_Pal.amxd`.
		- Producer Pal's MCP server, installed as a Claude Desktop extension or run with npx.
		- For clip automation, plug-in and preset loading, audio-to-MIDI, and undo and redo: the Producer Pal remote script in the User Library under `Remote Scripts/Producer_Pal`, chosen as a control surface in Live's Tempo & MIDI settings with Input and Output set to None.
	- ## Sets and templates
		- Checked on [[2026-12-01 Tue]] in the Set files under `assets/Ableton/Project/`.
		- [[GitP/A/Template/LPP-Seq/Set]]: meets it with [[GitP/A/Template/LPP-Seq/Set/Track/Producer Pal]].
		- [[GitP/A/Session/26/11/25-Wed/Set]]: meets it with [[GitP/A/Session/26/11/25-Wed/Set/Track/Producer Pal]].
		- [[GitP/A/Template/Pattern A and B/Set]]: has no `Producer Pal` track. Live 11.3.43 saved it, and Producer Pal needs Live 12.3 or later.
