logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Keyshort/LSP/Navigation]], [[nvim/Plugin/snacks.nvim/Words]]

- # How can I go to the next and previous occurrence of the word under the cursor in [[vim]], [[nvim]] or [[LazyVim]]?
	- ## [[AI Answer]]
		- **Short answer:** put the cursor on the word, press `*` to jump to the next match, then `n` for the next one and `N` for the previous one. `#` does the same search backward, so it jumps to the previous match first. In LazyVim, `]]` and `[[` also step between uses of the word, but only in a file where a language server is attached.
		- AI-researched on 2026-12-28 from Neovim 0.13.0's `:help star`, `:help #` and `:help gstar`, LazyVim's key mappings and the snacks.nvim words module, all read from the copies installed on this machine.
		- **The two ways, side by side**
			- | Key | What it does | Needs | Moves with `n` and `N` |
			  | --- | --- | --- | --- |
			  | `*` | Searches forward for the whole word under the cursor and jumps to the next match | Nothing; works in any buffer | Yes |
			  | `#` | Same, but searches backward | Nothing | Yes |
			  | `g*` and `g#` | Same as `*` and `#`, but also match the word inside longer words, so `get` also finds `target` | Nothing | Yes |
			  | `]]` and `[[` | Jump to the next or previous use of the symbol under the cursor, according to the language server | A language server that supports document highlight | No |
			  | `<a-n>` and `<a-p>` (Alt-n, Alt-p) | Same as `]]` and `[[`, but wrap around at the ends of the file | Same | No |
		- **How `*` works** ([[Answer/Official]] from `:help star` in Neovim's own help)
			- `*` runs a search for the word as if you had typed `/\<word\>`. The `\<` and `\>` mean the match must start and end at a word boundary, so `*` on `cat` does not stop at `category`.
			- The search is plain text. Nothing needs to understand the language, so it works in a Markdown page, a log file or a shell script.
			- It sets the last search that Vim remembers. That is why `n` and `N` work afterward, and why `:set hlsearch` highlights every match.
			- If the cursor is not on a word, Neovim uses the first word after the cursor on that line.
			- It uses `ignorecase` but not `smartcase`. LazyVim turns on both options, so `*` on `Foo` also finds `foo`.
			- `g*` and `g#` drop the `\<` and `\>`, which makes partial matches count.
			- In Visual mode, `*` and `#` search for the selected text, not for a word.
			- A count goes before the key: `3*` jumps to the third match.
		- **How `n` and `N` behave in LazyVim**
			- In plain Vim, `n` repeats the search in its own direction, so after `#` the `n` key goes backward.
			- LazyVim maps `n` to always go forward and `N` to always go backward, whichever of `*` or `#` you used. The mapping is in `lua/lazyvim/config/keymaps.lua`, and it also opens any fold around the match.
			- So in LazyVim, after `*` or `#`, `n` means next and `N` means previous. Plain Neovim needs `*` and `#` to set the direction first.
		- **How `]]` and `[[` work** (from the LazyVim and snacks.nvim source)
			- LazyVim maps them in `lua/lazyvim/plugins/lsp/init.lua`. The mapping calls `Snacks.words.jump` and is only active in a buffer whose language server supports `textDocument/documentHighlight`.
			- That is the request an editor sends to ask which places in the file refer to the same symbol as the one under the cursor. The words module in snacks.nvim sends it as you pause, keeps the highlighted ranges, and jumps to the next or previous range.
			- Because the answer comes from the language server, `]]` knows that `name` the parameter and `name` the unrelated variable are different symbols. `*` does not; it just matches letters.
			- It does not change the last search that Vim remembers. After `]]`, pressing `n` repeats your last `/` or `*` search, not the reference jump, and no search highlight appears. Press `]]` again to keep going.
			- A count works: `3]]` jumps three references ahead. It stops at the last one and shows "No more references"; `<a-n>` wraps instead.
			- With no language server, such as in a Markdown page, `]]` is not mapped by LazyVim. Neovim's own `]]` then runs and jumps to the next section start in the file, which is not a word search.
		- **Which to use**
			- In code with a language server, use `]]` and `[[` when you want to follow one symbol and skip same-spelled names that mean something else.
			- Everywhere else, and whenever you want every spelling of the word, use `*`, `#`, `n` and `N`.
		- **Changes in codekiln's own configuration**
			- None. A search of the Neovim config in the dotfiles found no remapping of `*`, `#`, `g*`, `g#`, `]]`, `[[`, `<a-n>`, `<a-p>`, `n` or `N`, and none of the snacks.nvim words settings. LazyVim's defaults apply, and the lock file pins snacks.nvim at commit `f0b53692`.
			- Related: [[LazyVim/Keyshort/Search]] has `<leader>sw`, which greps for the word under the cursor across files instead of stepping within the file.
		- **Flashcards for these keys**
			- [[vim/Keyshort/Search-Forward-for-the-Word-Under-the-Cursor]] covers `*` and `g*`.
			- [[vim/Keyshort/Search-Backward-for-the-Word-Under-the-Cursor]] covers `#` and `g#`.
			- [[vim/Keyshort/Go-to-the-Next-Match-of-the-Last-Search]] covers `n`.
			- [[vim/Keyshort/Go-to-the-Previous-Match-of-the-Last-Search]] covers `N`.
			- [[LazyVim/Keyshort/LSP/Navigation]] covers `]]` ([[Key/Right-Square-Bracket]] twice) and `[[` ([[Key/Left-Square-Bracket]] twice) in its card Step Between References in the Buffer.
