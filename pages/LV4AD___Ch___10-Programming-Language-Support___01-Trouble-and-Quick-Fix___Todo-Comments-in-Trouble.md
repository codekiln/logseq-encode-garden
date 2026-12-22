logseq-entity:: [[Logseq/Entity/Card]], [[Logseq/Entity/Keyshort]]

- ### 1. What [[Keyshort]]s jump to the next and previous TODO comment in the current file, and 2. what [[Keyshort]] lists every TODO in the project in [[nvim/Plugin/trouble.nvim]]? [[Card]]
	- 1. `]t` / `[t` — "Next Todo Comment" / "Previous Todo Comment", current file only ([[nvim/Plugin/todo-comments.nvim]])
	- 2. `<leader>xt` — "Todo (Trouble)", across files; `<Enter>` on a line opens it. `<leader>xT` limits the list to TODO, FIX and FIXME.
