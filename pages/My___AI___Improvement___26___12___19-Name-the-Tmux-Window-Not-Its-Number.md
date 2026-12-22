logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- An agent that points me at a tmux window leads with the window's name, its `<id>-<slug>`, and its session, and gives `session:index` only as a secondary detail. A `tmux switch-client -t '=<session>:<window-name>'` target names the window, so it stays right as windows are renumbered.
- ## Why
	- On [[2026-12-19 Sat]] I wrote: "if you had mentioned the id with the slug of the window rather than the address, it would have been easier to be sure I knew which window." A manager had told me a worker was in `logseq-gardener:4`; the worker was in window 3, and window 4 held another worker by then.
- ## Where it lives
	- [[My/AI/Rule/How to Communicate Effectively With Me/A pointer carries a link, an id with a slug, and a reason]] gains a tmux window example, with the target form checked on tmux 3.8a.
	- [logseq-encode-garden#845 name a tmux window by its id-slug, not its index](https://github.com/codekiln/logseq-encode-garden/pull/845) adds the example to the pointer rule and this page.
- ## How it is checked
	- There is no mechanical check yet. The bare-reference stop hook in my dotfiles could flag a bare `session:N` window address; that is handed to the process manager.
