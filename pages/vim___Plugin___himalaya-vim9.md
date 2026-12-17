logseq-entity:: [[Logseq/Entity/Software/Project]]
- # [himalaya-vim9](https://github.com/pimalaya/himalaya-vim9)
	- [[GitHub/Star]]s: 145 as of [[2026-12-17 Thu]]. MIT licensed. The old pimalaya/himalaya-vim repository redirects here.
	- Vim frontend for the [[Himalaya]] CLI, written in Vim script.
	- The `v2` branch is Vim9 script only, which [[nvim]] cannot run.
	- The `master` branch is legacy Vim script with Neovim job support and Telescope, fzf and fzf-lua pickers; it loads in Neovim. Its last commit, `fix(neovim): check job exit code`, is from 2026-09-28.
	- `master` was written for Himalaya CLI `v1.0.0-beta` and calls `--output json`, `envelope list --max-width`, `--folder` and `template write/reply/send`, all removed or renamed in Himalaya v3.
	- The README asks for new maintainers.
	- Reviewed in [[ChatGPT/Deep-Research/Report/26/12/Choosing-a-Terminal-Email-Setup-for-LazyVim-and-Neovim]]
