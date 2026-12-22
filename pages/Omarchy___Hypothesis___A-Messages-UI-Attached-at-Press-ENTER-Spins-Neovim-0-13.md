logseq-entity:: [[Logseq/Entity/Hypothesis]]
status:: supported
since:: [[Omarchy/Log/26/12/21-Mon]]

- # Claim
	- On Neovim 0.13, a Neovim already held at Press ENTER spins once a UI that draws messages itself attaches, such as [[nvim/Plugin/noice.nvim]]. Neovim's wait at the prompt checks for such a UI only when it starts. Since [neovim/neovim#42793](https://github.com/neovim/neovim/pull/42793), first released in 0.13.0, the wait also runs pending events, and each pass shows the prompt again. A UI that draws messages gets each copy as a new message, and its own scheduled work wakes the wait for the next pass. Each copy stays in memory.
	- noice sends no Enter here. It answers only a prompt of the kind `return_prompt`, and these copies arrive as plain messages.
- # Fixes that rest on it
	- [codekiln/dotfiles PR 858 · show a long message for 3 s instead of holding Neovim at Press ENTER](https://github.com/codekiln/dotfiles/pull/858): merged. A long message shows for 3 s instead of holding Neovim at Press ENTER, so the spin has no prompt to start from.
	- Reporting it to Neovim is open: [[nvim/Decision/Report-That-a-UI-Attached-at-Press-ENTER-Spins]].
- # Prediction
	- ## If right
		- A Neovim held at Press ENTER, then given noice, grows by tens of MB a second, with the prompt arriving as a message far more often than any key is pressed. The same Neovim on 0.12.6 stays flat. With the 3 s setting, no Neovim holds at the prompt and none spins.
	- ## If wrong
		- A held Neovim given noice stays within about 10 MB over 5 minutes, or a Neovim on 0.12.6 spins the same way.
- # Deciding evidence
	- The repro in [codekiln/dotfiles#962 · test whether noice attached at Press ENTER spins a held Neovim](https://github.com/codekiln/dotfiles/issues/962#issuecomment-7933718844), run on each new Neovim release until the upstream fix lands.
	- The real Neovim of 2026-12-21 grew about 50 MB a minute, and the repro grows about 65 MB a second. Something slowed the real one, perhaps the throttle at its scope's soft ceiling, or a second cause was at work. A held Neovim on 0.12.6 without lsg also grew, about 6 MB a minute, which the spin doesn't explain.
- # History
	- [[Omarchy/Log/26/12/21-Mon]]: held at Press ENTER with the old setting, then given noice at 15 s: private memory 32.4 MB at 15 s, 372.7 MB at 20 s, 1,703 MB at 40 s, when the test stopped it. noice received 4.7 million messages in 25 s, every one the prompt, and sent Enter zero times. Controls stayed flat: no noice, 32.5 to 40.2 MB over 300 s; noice loaded before the hold, never held, 34.2 to 42.8 MB; the 3 s setting with noice loaded late, never held, 34.7 to 41.8 MB. A plugin-free Neovim grew from 2.4 MB to 1 GB in about 6 s on 0.13.0 and stayed flat on 0.12.6 ([codekiln/dotfiles#962 · test whether noice attached at Press ENTER spins a held Neovim](https://github.com/codekiln/dotfiles/issues/962#issuecomment-7933718844)). Supported.
