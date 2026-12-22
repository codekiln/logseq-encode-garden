logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- Right after finished workers close, managers tidy tmux: windows renumber with no gaps, each session's manager stays in window 0 with its highest-priority worker in window 1, and the main manager's session comes first. Agents address windows by name or id, never by number, since numbers now change.
- ## Why
	- On 2026-12-22 I said: "In addition to cleaning up the workers that are finished and their tmux windows, they should also do some little cleaning up in terms of making sure that there are low indexes in the tmux session. ... The lower the window index, the higher the priority. And I need it to be regularly cleaned."
	- The tree view showed `dotfiles` windows numbered 20 to 26, numbers that told me nothing.
- ## Where it lives
	- [[My/AI/Rule/Tmux/Keep-Sessions-and-Windows-in-Priority-Order]] holds the process, and its Discussion page the reasons; [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] links it from the reaper's section.
	- [[AI/Coding/Idea/26/12/A-tmux-Tree-Ordered-by-Priority]] records the larger idea and the paths it could take later.
	- The `tmux:tidy` mise task and its timer go in my dotfiles, handed to dot-manager.
- ## How it is checked
	- No mechanical check yet. The `tmux:tidy` task's tests in the dotfiles will be the check once it lands.
