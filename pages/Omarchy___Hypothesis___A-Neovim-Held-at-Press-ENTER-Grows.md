logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: supported
since:: [[Omarchy/Log/26/12/21-Mon]]
fix:: [codekiln/dotfiles PR 858 · show a long message for 3 s instead of holding Neovim at Press ENTER](https://github.com/codekiln/dotfiles/pull/858)

- # Claim
	- A Neovim stopped at its Press ENTER prompt keeps allocating memory that it never frees, for as long as nobody answers the prompt.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 858 · show a long message for 3 s instead of holding Neovim at Press ENTER](https://github.com/codekiln/dotfiles/pull/858): merged. A long message shows for 3 s instead of holding Neovim at Press ENTER. Neovims started before it still hold the old setting until restarted.
- # Prediction
	- ## If right
		- No Neovim stays at a prompt (mode `r`) for more than 10 minutes, and the largest Neovim stays under 500 MB in the daily numbers.
	- ## If wrong
		- A Neovim started after the fix holds at Press ENTER, or a Neovim grows past 1 GB while answering in Normal mode.
- # Deciding evidence
	- Every Neovim's mode and memory in the capture and in the daily numbers; the count of held Neovims.
- # History
	- [[2026-12-20 Sun]]: three Neovims held at the same startup notice; one grew about 8 KB/s with nothing reading from it, while Neovims not at a prompt stayed flat ([codekiln/dotfiles#856 · two Neovims on Neovim 0.13 and lsg grew to 1.9 GB and stopped answering RPC](https://github.com/codekiln/dotfiles/issues/856)). Supported.
	- [[Omarchy/Log/26/12/21-Mon]]: the 2 GB heap of a manager's Neovim held about 5.24 million 368-byte records, each a copy of the Press ENTER prompt, allocated by Neovim itself. Supported.
	- [[Omarchy/Log/26/12/21-Mon]]: one mechanism found, on Neovim 0.13: [[Omarchy/Hypothesis/A-Messages-UI-Attached-at-Press-ENTER-Spins-Neovim-0-13]]. The 3 s setting kept the repro from holding at all. Supported.
