logseq-entity:: [[Logseq/Entity/Ableton/Trait]]

- # Arrangement Controls
	- The top-row pads of [[Launchpad/Custom/Available/1-Ableton-Ctrl]] and a few computer keys control Arrangement Record, Stop and the locators, so codekiln can record a performance and mark its sections from the Launchpad.
	- Ableton Trait
	  trait-key:: arrangement-controls
	  controller:: [[Launchpad/Custom/Available/1-Ableton-Ctrl]]
		- Controls
			- Arrangement Record
			  action:: record
			  cc:: 119
			  channel:: 16
			- Stop
			  action:: stop
			  cc:: 114
			  channel:: 16
			  key:: <
			- Set Locator
			  action:: set-locator
			  cc:: 116
			  channel:: 16
			  key:: ;
			- Previous Locator
			  action:: previous-locator
			  cc:: 117
			  channel:: 16
			  key:: j
			- Next Locator
			  action:: next-locator
			  cc:: 118
			  channel:: 16
			  key:: k
	- ## Controls in Live
		- [[Ableton/Live/UI/Control-Bar/Button/Arrangement-Record]], listed as Global Record in Live's MIDI Mappings list.
		- [[Ableton/Live/UI/Control-Bar/Button/Stop]].
		- [[Ableton/Live/UI/Arrangement-View/Button/Set-Locator]], listed as Add Locator.
		- [[Ableton/Live/UI/Arrangement-View/Button/Previous-Locator]] and [[Ableton/Live/UI/Arrangement-View/Button/Next-Locator]].
		- The Set file keeps these mappings in its `Transport` and `Locators` blocks ([[Ableton/File/.als]]).
	- ## Applying
		- [[GitP/mise/Task/ableton/sync]] writes the Arrangement Record and locator mappings from a page's `Controls` section and keeps the base Set's computer keys.
		- Stop and the computer keys are mapped by hand, in Live's MIDI Map and Key Map modes ([[Ableton/Live/UG/34 MIDI and Key Remote]]).
	- ## Outside the Set
		- [[Launchpad/Custom/Available/1-Ableton-Ctrl]] in [[Launchpad/Custom/Slot/1]].
		- Remote on for the `Launchpad Pro MK3 (LPProMK3 MIDI)` input in Live's MIDI settings ([[Launchpad/MIDI/Port/LPProMK3 MIDI]]).
	- ## Sets and templates
		- Checked on [[2026-12-01 Tue]] in the Set files under `assets/Ableton/Project/`.
		- [[GitP/A/Template/Pattern A and B/Set]]: falls short on Stop, which has the `<` key and no MIDI mapping. Arrangement Record and the locator mappings match. The template was mapped for [[Launchpad/Custom/Available/1-Arrangement]], which has no Stop pad.
		- [[GitP/A/Template/LPP-Seq/Set]]: falls short on Stop, which is mapped to CC 116 on channel 1. Custom Mode 1 sends Stop as CC 114 on channel 16, and CC 116 on channel 16 is its Set Locator pad. Arrangement Record, the locator mappings and the `<` key match.
		- [[GitP/A/Session/26/11/25-Wed/Set]]: the same as LPP-Seq, with Stop on CC 116 on channel 1.
