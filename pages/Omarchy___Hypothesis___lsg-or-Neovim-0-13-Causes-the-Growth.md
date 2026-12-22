logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: refuted
since:: [[2026-12-20 Sun]]

- # Claim
	- The logseq-gardener language server, the Copilot language server, or Neovim 0.13 itself leaks memory in a Neovim open on a garden page.
- # Fixes that rest on it
	- None merged. [codekiln/dotfiles#856 · two Neovims on Neovim 0.13 and lsg grew to 1.9 GB and stopped answering RPC](https://github.com/codekiln/dotfiles/issues/856) began on this claim.
- # Prediction
	- ## If right
		- A Neovim on 0.13 with lsg and Copilot grows without being held at a prompt.
	- ## If wrong
		- Neovims with the same setup stay flat when they aren't held.
- # Deciding evidence
	- Memory samples of Neovims on 0.13 with lsg and Copilot, held and not held.
- # History
	- [[2026-12-20 Sun]]: a repro with lsg and Copilot stayed at 22–27 MB of heap; five unheld 0.13 Neovims stayed flat over 20 minutes while the held one grew from 115 to 169 MB ([codekiln/dotfiles#856 · two Neovims on Neovim 0.13 and lsg grew to 1.9 GB and stopped answering RPC](https://github.com/codekiln/dotfiles/issues/856)). Refuted.
	- [[Omarchy/Log/26/12/21-Mon]]: turning lsg, Copilot or sidekick off changed nothing in a held repro. Refuted again.
	- [[Omarchy/Log/26/12/21-Mon]]: the claim as written stays refuted, since a Neovim that isn't held stays flat. But Neovim 0.13.0 is needed for one way a held Neovim grows: a plugin-free Neovim held at Press ENTER spins when a UI that draws messages attaches, on 0.13.0 and not on 0.12.6 ([codekiln/dotfiles#962 · test whether noice attached at Press ENTER spins a held Neovim](https://github.com/codekiln/dotfiles/issues/962#issuecomment-7933718844)). That claim is [[Omarchy/Hypothesis/A-Messages-UI-Attached-at-Press-ENTER-Spins-Neovim-0-13]].
