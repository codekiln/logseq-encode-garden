logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-20 Sun]]
week:: 2026-W51

- ## What changed
	- After the Neovim activity check passes, the agent applies the requested file edit and reloads any open buffers. When the check reports activity in the file, the agent queues the edit for later.
- ## Why
	- [[2026-12-20 Sun]]: a journal edit was queued even though the activity check had passed. That left a review and save for me to handle before the edit could be committed.
- ## Where it lives
	- [[My/AI/Rule/Reload-My-Neovim-After-You-Change-a-File]] states when an agent applies an edit and when it queues one.
	- [[My/AI/Improvement/26/12/19-Startup-Rule-Quotes-Its-Garden-Pages]] describes how the first bullet reaches the shared startup rule.
	- [logseq-encode-garden#875 · Apply requested edits directly when Neovim is idle](https://github.com/codekiln/logseq-encode-garden/pull/875) makes the direct-write instruction explicit.
- ## How it is checked
	- The Neovim activity task checks whether a file is idle. The dotfiles startup-rule check compares the generated excerpt with the garden rule. There is no mechanical check that an agent applies a requested edit directly after the activity check passes.
