logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- On Omarchy, Ghostty, tmux and Git keep Omarchy's shipped file and gain the dotfiles' settings through one include line placed last, while other systems get plain files; `mise run update` reports any edit to a config the dotfiles leave to Omarchy, and triage no longer calls such an edit expected. The class: one machine's configs handled six different ways, so a hand edit goes unrecorded.
- ## Why
	- [dotfiles#692 one way to layer my dotfiles over Omarchy's shipped configs](https://github.com/codekiln/dotfiles/issues/692), 2026-12-19: I want one way to put my settings on top of a config Omarchy ships, so most of the dotfiles work the same on macOS, WSL and Omarchy and survive `omarchy-update`.
- ## Where it lives
	- [dotfiles#700 Report edits to Omarchy configs the dotfiles leave unmanaged](https://github.com/codekiln/dotfiles/pull/700), for [dotfiles#697](https://github.com/codekiln/dotfiles/issues/697), adds `omarchy:config-drift` and the triage change.
	- [dotfiles#704 layer the dotfiles over Omarchy's shipped configs, Ghostty first](https://github.com/codekiln/dotfiles/pull/704) and [dotfiles#710 layer tmux and Git on Omarchy; plain files elsewhere](https://github.com/codekiln/dotfiles/pull/710), for [dotfiles#692](https://github.com/codekiln/dotfiles/issues/692), with the dotfiles' own agent rule.
- ## How it is checked
	- `test/omarchy-config-drift.sh` and `test/omarchy-config-layering.sh`, run by Lefthook.
