logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Keyshort/LSP/Navigation]], [[nvim/Plugin/snacks.nvim/Words]]

- # How can I go to the next and previous occurrence of the word under the cursor in [[vim]], [[nvim]] or [[LazyVim]]?
	- ## [[AI Answer]]
		- **Short answer:** put the cursor on the word, press `*` ([[*]]) to jump to the next match, then `n` ([[Key/N]]) for the next one and `N` ([[⇧]] + [[Key/N]]) for the previous one. `#` ([[#]]) does the same search backward, so it jumps to the previous match first. These keys come from Vim, and Neovim keeps them. In LazyVim, `]]` ([[Key/Right-Square-Bracket]] [[Key/Right-Square-Bracket]]) and `[[` ([[Key/Left-Square-Bracket]] [[Key/Left-Square-Bracket]]) also step between uses of the word, but only in a file where a language server is attached.
		- **Where each key comes from:** Vim has `*`, `#`, `g*` ([[Key/G]] [[*]]), `g#` ([[Key/G]] [[#]]), `n` and `N` built in, and Neovim keeps them as they are. Neovim adds one thing: `*` and `#` in Visual mode. LazyVim changes `n` and `N`, and adds `]]`, `[[`, `<a-n>` ([[⌥]] + [[Key/N]]) and `<a-p>` ([[⌥]] + [[Key/P]]) through the snacks.nvim plugin it ships. Neovim's `:help vim-differences` lists everything Neovim adds to Vim's keys; LazyVim's own changes are in its source.
		- AI-researched on 2026-12-28 from Neovim 0.13.0's `:help star`, `:help #` and `:help gstar`, LazyVim's key mappings and the snacks.nvim words module, all read from the copies installed on this machine.
		- **Each key, where it comes from, what it needs, and whether `n` and `N` follow it**
			- | Key | Comes from | What it does | Needs | `n` and `N` follow it |
			  | --- | --- | --- | --- | --- |
			  | `*` | Vim | Searches forward for the whole word under the cursor and jumps to the next match | Nothing; works in any buffer | Yes |
			  | `#` | Vim | Same, but searches backward | Nothing | Yes |
			  | `g*` and `g#` | Vim | Same as `*` and `#`, but also match the word inside longer words, so `get` also finds `target` | Nothing | Yes |
			  | `n` and `N` | Vim; LazyVim changes them | Go to the next or previous match of the last search | A search, such as one from `*` | Not applicable |
			  | `]]` and `[[` | LazyVim, through snacks.nvim; in Vim they jump between sections instead | Jump to the next or previous use of the symbol under the cursor, according to the language server | A language server that supports document highlight | No |
			  | `<a-n>` and `<a-p>` (Alt-n, Alt-p) | LazyVim, through snacks.nvim | Same as `]]` and `[[`, but wrap around at the ends of the file | Same | No |
		- **How `*` works in Vim and Neovim** ([[Answer/Official]] from `:help star` in Neovim's own help)
			- `*` runs a search for the word as if you had typed `/\<word\>`. The `\<` and `\>` mean the match must start and end at a word boundary, so `*` on `cat` does not stop at `category`.
			- The search is plain text. Nothing needs to understand the language, so it works in a Markdown page, a log file or a shell script.
			- It sets the last search that Vim remembers. That is why `n` and `N` work afterward, and why `:set hlsearch` highlights every match.
			- If the cursor is not on a word, Neovim uses the first word after the cursor on that line.
			- It uses `ignorecase` but not `smartcase`. Vim and Neovim leave `ignorecase` off, so `*` on `Foo` finds only `Foo`. LazyVim turns on both options, so in LazyVim `*` on `Foo` also finds `foo`.
			- `g*` and `g#` drop the `\<` and `\>`, which makes partial matches count.
			- In Neovim, `*` and `#` in Visual mode search for the selected text, not for a word. Neovim adds this as a default mapping (`:help default-mappings`); Vim does not have it.
			- A count goes before the key: `3*` ([[Key/3]] [[*]]) jumps to the third match.
		- **How LazyVim changes `n` and `N`**
			- In Vim and Neovim, `n` repeats the search in its own direction, so after `#` the `n` key goes backward.
			- LazyVim maps `n` to always go forward and `N` to always go backward, whichever of `*` or `#` you used. The mapping is in `lua/lazyvim/config/keymaps.lua`, and it also opens any fold around the match.
			- So in LazyVim, after `*` or `#`, `n` means next and `N` means previous. In Vim and Neovim, `n` follows the direction that `*` or `#` set.
		- **How LazyVim's `]]` and `[[` work** (from the LazyVim and snacks.nvim source)
			- LazyVim maps them in `lua/lazyvim/plugins/lsp/init.lua`. The mapping calls `Snacks.words.jump` and is only active in a buffer whose language server supports `textDocument/documentHighlight`.
			- That is the request an editor sends to ask which places in the file refer to the same symbol as the one under the cursor. The words module in snacks.nvim sends it as you pause, keeps the highlighted ranges, and jumps to the next or previous range.
			- Because the answer comes from the language server, `]]` knows that `name` the parameter and `name` the unrelated variable are different symbols. `*` does not; it just matches letters.
			- It does not change the last search that Vim remembers. After `]]`, pressing `n` repeats your last `/` or `*` search, not the reference jump, and no search highlight appears. Press `]]` again to keep going.
			- A count works: `3]]` ([[Key/3]] [[Key/Right-Square-Bracket]] [[Key/Right-Square-Bracket]]) jumps three references ahead. It stops at the last one and shows "No more references"; `<a-n>` wraps instead.
			- With no language server, such as in a Markdown page, LazyVim does not map `]]`. Vim's own `]]`, which Neovim keeps, then runs and jumps to the next section start in the file, which is not a word search.
		- **When to use the word search and when to use the language server's jumps**
			- In code with a language server, use `]]` and `[[` when you want to follow one symbol and skip same-spelled names that mean something else.
			- Everywhere else, and whenever you want every spelling of the word, use `*`, `#`, `n` and `N`.
		- **Whether codekiln's own configuration changes these keys**
			- None. A search of the Neovim config in the dotfiles found no remapping of `*`, `#`, `g*`, `g#`, `]]`, `[[`, `<a-n>`, `<a-p>`, `n` or `N`, and none of the snacks.nvim words settings. LazyVim's defaults apply, and the lock file pins snacks.nvim at commit `f0b53692`.
			- Related: [[LazyVim/Keyshort/Search]] has `<leader>sw` ([[Key/Space]] [[Key/S]] [[Key/W]]), which greps for the word under the cursor across files instead of stepping within the file. LazyVim's leader key is Space.
		- **Flashcards for these keys**
			- [[vim/Keyshort/Search-Forward-for-the-Word-Under-the-Cursor]] covers `*` and `g*`.
			- [[vim/Keyshort/Search-Backward-for-the-Word-Under-the-Cursor]] covers `#` and `g#`.
			- [[vim/Keyshort/Go-to-the-Next-Match-of-the-Last-Search]] covers `n`.
			- [[vim/Keyshort/Go-to-the-Previous-Match-of-the-Last-Search]] covers `N`.
			- [[LazyVim/Keyshort/LSP/Navigation]] covers `]]` and `[[` in its card Step Between References in the Buffer.
