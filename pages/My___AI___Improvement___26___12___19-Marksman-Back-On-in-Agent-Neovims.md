logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- Every Neovim an agent opens beside itself runs [[Marksman]] again, and `gd` on a Markdown link is Marksman's. The switch that kept it off (`NVIM_MARKSMAN=off`, `:MarksmanOn`, `tmux:ai-lazyvim --marksman`) and the `rg` lookup that stood in for `gd` are gone. The real fault was in the dotfiles' own disk watcher, which now filters ignored files correctly and sends Marksman at most one batch every 10 seconds.
- ## Why
	- On [[2026-12-18 Fri]], about the change that replaced `gd`: "It sounds a little bit like I complained to my AI that Marksman crashes, and then my AI somehow disables Marksman, and then the functionality I rely on Marksman for gets replaced via another means rather than fixing Marksman. It seems like chances are the problem is just a misconfiguration of Marksman." The watcher read `git check-ignore` line by line, where git quotes non-ASCII paths, so a worktree's pages with names like `✅` reached every Marksman at once. It also sent a notice per save, and each one costs Marksman a pass over the whole workspace. A dozen servers then crashed together. With the fix, thirteen Neovims held through a worktree-sized burst at a load of 14, where the old watcher reached 48 and lost all thirteen.
- ## Where it lives
	- [dotfiles#794 fix(nvim): Marksman back on in agent Neovims; the watcher filters quoted names and throttles](https://github.com/codekiln/dotfiles/pull/794) changes `marksman.lua`, `tmux:ai-lazyvim` and the `tmux-ai-lazyvim` skill, and its OpenSpec change `marksman-watcher-sends-less` records the measurements.
	- [dotfiles#791 Marksman exits under load because the disk watcher sends a notice for every save](https://github.com/codekiln/dotfiles/issues/791) is the issue it closes.
- ## How it is checked
	- `test/nvim-marksman-sees-new-files.sh` in the dotfiles checks that an ignored page whose name git quotes stays unknown to Marksman, and that three pages saved over 1.5 seconds reach it as one notice. It fails against the old watcher.
