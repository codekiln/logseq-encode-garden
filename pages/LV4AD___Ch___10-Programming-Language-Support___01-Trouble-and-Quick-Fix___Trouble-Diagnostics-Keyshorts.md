logseq-entity:: [[Logseq/Entity/Card]], [[Logseq/Entity/Keyshort]]

- ### 1. What [[Keyshort]] shows every diagnostic in the workspace in [[nvim/Plugin/trouble.nvim]], and 2. what [[Keyshort]] shows only the current file's? [[Card]]
	- 1. `<leader>xx` — "Diagnostics (Trouble)", the whole workspace (or every open buffer, for some language servers)
	- 2. `<leader>xX` — "Buffer Diagnostics (Trouble)", the current file
	- The book has these the other way around; the answers above are what codekiln's [[LazyVim]] does.
