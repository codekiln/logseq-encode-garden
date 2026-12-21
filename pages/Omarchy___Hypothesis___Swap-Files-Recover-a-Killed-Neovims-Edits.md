logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: open
since:: [[Omarchy/Log/26/12/21-Mon]]
fix:: [codekiln/dotfiles PR 848 · restore a killed Neovim's unsaved text from its swap file](https://github.com/codekiln/dotfiles/pull/848)

- # Claim
	- With swap files on, a Neovim that is killed with unsaved edits can have them restored when it starts again.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 848 · restore a killed Neovim's unsaved text from its swap file](https://github.com/codekiln/dotfiles/pull/848): merged. Its startup notice about recovered text is the notice that held the restarted Neovim on 2026-12-20, per [[Omarchy/Hypothesis/A-Long-Startup-Notice-Holds-a-Restarted-Neovim]].
- # Prediction
	- ## If right
		- The next kill of a Neovim with unsaved edits is followed by a restart that offers them back.
	- ## If wrong
		- Unsaved edits are lost again after a kill.
- # Deciding evidence
	- The kill's capture lists each Neovim's modified buffers; the Neovim's next start shows whether they came back.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: no Neovim with unsaved edits was killed. Not tested.
