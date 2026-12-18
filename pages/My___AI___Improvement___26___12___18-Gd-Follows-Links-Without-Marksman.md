logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- In the Neovim beside an agent, which runs no Marksman, `gd` on a wikilink or a Markdown link opens the linked page at its heading. It starts no language server, so nobody needs to know about `:MarksmanOn`.
- ## Why
	- On 2026-12-18 I pressed `gd` on a wikilink in an agent's LazyVim and nothing happened, because [[My/AI/Improvement/26/12/18-Marksman-Off-in-Agent-Neovims]] had turned Marksman off there. Starting Marksman on `gd` in every window would have brought back the dozen servers that overloaded the machine, so `gd` finds the page itself with `rg`.
- ## Where it lives
	- [dotfiles#680 feat(nvim): gd follows Markdown links without Marksman in agent Neovims](https://github.com/codekiln/dotfiles/pull/680) adds the `gd` mapping to `marksman.lua`, for [dotfiles#679](https://github.com/codekiln/dotfiles/issues/679). Its `design.md` says why this beat a shared Marksman or a cap.
	- [dotfiles#681 docs: sync and archive the gd-without-marksman change](https://github.com/codekiln/dotfiles/pull/681) adds the `nvim-gd-without-marksman` spec.
- ## How it is checked
	- `test/nvim-gd-without-marksman.sh` in the dotfiles opens links with headings, aliases and an ignored worktree copy in headless Neovim, and checks that no server starts.
