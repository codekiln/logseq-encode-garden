logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- When `mise run nvim:idle` finds me writing in a file, an agent queues its change as a file merge request with `mise run nvim:merge-request` and moves on. My Neovim posts a notice, and the statusline pulses while the request waits. I preview it with `<leader>mm` and accept it, schedule it for when I leave the buffer, or decline it. Accepting merges it into my buffer, keeping every line of mine, as one undo step.
- ## Why
	- [[2026-12-20 Sun]] ~08:20, after two agents reloaded pages under me that morning: "I think we might need some kind of 'file merge request' notification where I could finish my thought then schedule that huge change."
	- Later that day, while the request was being built: "It would be great if there was some kind of visual affordance that agents are waiting to write to the file. Maybe some kind of slow pulsing or something. I don't mean to invent a brand new thing. If there are existing LazyVim-centric ways to do this, then maybe we should kind of look at those."
	- Holding the change, the stopgap from [[My/AI/Improvement/26/12/20-Hold-a-Write-While-I-Type-in-the-File]], left it in the agent's worktree, where I couldn't see it or choose when it landed.
- ## Where it lives
	- [[My/AI/Rule/Reload-My-Neovim-After-You-Change-a-File]] tells an agent to queue a request when `nvim:idle` exits 1.
	- [dotfiles#819 File merge request: queue an agent's change to an open file for LazyVim](https://github.com/codekiln/dotfiles/pull/819) adds the `nvim:merge-request` task, the `<leader>m` keys, and the [[nvim/Plugin/lualine.nvim]] statusline cue, for [dotfiles#814 File merge request](https://github.com/codekiln/dotfiles/issues/814). Its design is in [dotfiles#817 Design the file merge request for agent changes to open files](https://github.com/codekiln/dotfiles/pull/817).
	- [logseq-encode-garden#866 Queue a change to an open file as a file merge request](https://github.com/codekiln/logseq-encode-garden/pull/866) changes the reload rule and adds this page.
- ## How it is checked
	- `test/nvim-merge-request.sh` in the dotfiles, run by lefthook, drives two headless Neovims. It checks that queueing leaves the file alone and keeps Insert mode, that a second request supersedes the first, that the preview changes nothing, that accepting keeps my line before the agent's with no markers and undoes with one `u`, that declining and scheduling set the state `--status` reports, and that the statusline cue shows.
	- No check yet makes sure an agent queues a request when `nvim:idle` exits 1. The rule is the only guard.
