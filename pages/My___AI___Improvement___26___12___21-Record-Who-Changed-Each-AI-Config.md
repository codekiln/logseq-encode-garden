logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- Every AI config file the harnesses read in the home folder is listed in the dotfiles with what manages it, and each change to one goes into a local git journal with its time, the session that made it and its reason, or a note that the reason is unknown. A change made outside the dotfiles, by a slash command such as `/auto-mode-setup`, a permission prompt or an agent's own edit, reaches one update report, and triage brings it into the dotfiles or records why it stays on the machine. The class: a setting that shapes every agent changed by a tool with no record of who changed it or why.
- ## Why
	- codekiln, through garden-manager, on 2026-12-21: "all AI configs need to be centrally managed in my dotfiles... a system in my dotfiles that's a little bit more rigorous with respect to recording the provenance of the AI system changes."
	- Nobody could say when the auto mode tmux rules entered `~/.claude/settings.json`. Claude Code's transcripts later showed `/auto-mode-setup` wrote only `autoMode.environment` on 2026-12-19 at 18:16 EST, and the rules arrived at 19:26 EST from the dotfiles.
- ## Where it lives
	- [dotfiles#932 Record the provenance of every AI config change](https://github.com/codekiln/dotfiles/pull/932), for [dotfiles#879](https://github.com/codekiln/dotfiles/issues/879): the inventory, the `ai-config` journal, the Omarchy path unit, the update warning and the triage skill text.
	- [dotfiles#931 Capture AI config changes on macOS the moment a harness writes them](https://github.com/codekiln/dotfiles/issues/931): the macOS watcher still to come.
- ## How it is checked
	- `test/ai-config-provenance.sh` in the dotfiles, run by Lefthook, checks the inventory's reasons, the source found from fixture transcripts, the once-only report and the masked token.
