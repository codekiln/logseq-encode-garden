logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- `nvim:update-plugins` reads mise's `minimum_release_age_excludes` and moves a listed plugin to its newest release, so lsg's Neovim plugin and the `lsg` binary name the same release. The class: two copies of one exemption that drift apart.
- ## Why
	- [dotfiles#629 nvim:update-plugins holds lsg's Neovim plugin a day behind the lsg binary](https://github.com/codekiln/dotfiles/issues/629), 2026-12-18: after `mise run update` the `lsg` binary was on the newest release and its Neovim plugin a day behind.
- ## Where it lives
	- [dotfiles#682 update-plugins follows lsg's plugin to its newest release, as mise does](https://github.com/codekiln/dotfiles/pull/682), for [dotfiles#629](https://github.com/codekiln/dotfiles/issues/629). [[My/AI/Improvement/26/12/20-New-lsg-Releases-Reach-Every-Neovim-Without-Me]] later moved the plugin out of `lazy-lock.json`.
- ## How it is checked
	- `test/nvim-update-plugins.sh` in the dotfiles.
