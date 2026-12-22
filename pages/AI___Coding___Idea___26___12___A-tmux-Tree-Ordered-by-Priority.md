date-created:: [[2026-12-22 Tue]]
see-also:: [[My/AI/Rule/Tmux/Keep-Sessions-and-Windows-in-Priority-Order]], [[AI/App/Idea/Threadgarden/Thread/26/12/19-tmux-Sessions-as-Garden-Entities]]

- # A tmux tree ordered by priority
	- The [[tmux]] tree view ([[tmux/Prefix]] `s`) as a priority list: my highest-priority session on top, and within each session my highest-priority window on top. The lower the index, the higher the priority.
		- Session 0, window 0 is the top-level manager of the computer: `work` on my work Mac, `gardens` on Omarchy.
		- Session 0, window 1 is the highest-priority worker of that manager.
		- Every other session follows the same shape: its manager in window 0, its workers after it by priority.
	- The order is kept clean on a schedule. Managers already close finished workers and their windows; right after that, they close the gaps the closed windows leave and put the windows back in priority order.
	- ## Where it could go later
		- A dedicated application that wraps tmux.
		- A [[Person/codekiln/GitHub/logseq-gardener]] affordance that shows and orders sessions in a garden.
		- A [[nvim]] plugin.
		- None is chosen. tmux itself is the first step: [[My/AI/Rule/Tmux/Keep-Sessions-and-Windows-in-Priority-Order]] is the process managers run until something better exists.
	- ## What exists today
		- [[tmux/session/Picker/Q/What-do-the-numbers-to-the-left-of-the-colons-in-the-tmux-tree-view-mean]] — the question that started this: today the numbers are window indexes with gaps, and mean nothing about priority.
		- [[tmux/session/Picker/Q/Is-there-an-easy-way-to-reorder-the-sessions-in-the-session-picker]] — tmux sorts sessions only by id, name or activity, and can't renumber a session's id.
		- [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] — the main manager per computer, and the timer that closes finished workers.
	- [[My Note]] [[2026-12-22 Tue]]
		- > In addition to cleaning up the workers that are finished and their tmux windows, they should also do some little cleaning up in terms of making sure that there are low indexes in the tmux session. ... in an ideal world I would have something like the tmux tree view, except that it would have my highest priority item, highest priority sessions on top, and then within each session my highest priority windows on top ... if I go to the 0th session and the 0th window, then I would be at my top level manager. And then if I go to the first window of my 0th session, then I would be in the highest priority worker for my main manager for that computer. Now, eventually I may find some other way to achieve this ... Maybe I'll make a dedicated application that wraps tmux, or maybe I'll make a logseq gardener affordance for doing this in a garden. Maybe I'll do it with a Neovim plugin, I don't know. But I want to move toward that direction, and I want this idea to be recorded. ... The lower the window index, the higher the priority. And I need it to be regularly cleaned.
