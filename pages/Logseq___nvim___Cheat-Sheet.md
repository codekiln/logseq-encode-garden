see-also:: [[Obsidian/nvim/Cheat-Sheet]], [[Person/codekiln/GitHub/logseq-gardener]], [[LazyVim/plugins/extras/lang/markdown]]

- # Logseq in nvim Cheat Sheet
	- Writing [[Logseq]] pages in this garden with [[LazyVim]]. In a garden, `lsg lsp` from [[Person/codekiln/GitHub/logseq-gardener]] is the language server, and [[Marksman]] doesn't start.
	- `<leader>` is `Space`.
	- ## Spelling
		- Spell checking is on in every Markdown buffer, with `spelllang=en`. LazyVim turns it on, with `wrap`, for text file types.
		- | Key          | Action                                                                           |
		  | ------------ | -------------------------------------------------------------------------------- |
		  | `]s` / `[s`  | Next / previous misspelled word, rare word or word of another region             |
		  | `]S` / `[S`  | Next / previous misspelled word, skipping rare words and words of another region |
		  | `z=`         | Suggestions in a which-key menu of 20; press its number to take one              |
		  | `zg`         | Add the word under the cursor to the good-word list                              |
		  | `zug`        | Undo `zg`                                                                        |
		  | `zw`         | Mark the word under the cursor as bad                                            |
		  | `zuw`        | Undo `zw`                                                                        |
		  | `zG` / `zW`  | Same as `zg` / `zw`, for this session only                                       |
		  | `<leader>us` | Toggle spell checking in this window                                             |
		- `zg` writes to `~/.local/share/nvim/site/spell/en.utf-8.add`. `chezmoi apply` merges that list with the copy in the dotfiles, and `tend-dotfiles` records it there, so every machine gets the same words.
		- Spell skips `[[page links]]`, `#[[tag links]]` and `` `code` ``, which Tree-sitter marks `@nospell`.
		- Spell flags bare URLs, `#tags` without brackets, words in property lines that aren't in the dictionary, the hex parts of a `((block ref))` id, and names such as `codekiln`, `nvim` and `lsg`.
	- ## Add every real word on the page at once
		- The `nvim-spell-review` agent skill reads every word spell check underlines in the page, adds the names, tools and terms with `:spellgood`, and lists the typos with a suggestion and the words it was unsure of. It leaves the page's text alone.
		- | Key          | Action                                                                     |
		  | ------------ | -------------------------------------------------------------------------- |
		  | `<leader>az` | Send `Use the nvim-spell-review skill on @<file>` to the sidekick.nvim CLI |
		  | `<leader>ap` | sidekick.nvim's prompt picker; `spell` sends the same prompt               |
		- From an agent in another tmux pane, name the page or the pane nvim runs in: "Use the nvim-spell-review skill on pane `%4`".
		- The underlines clear at once in the nvim the agent read; another running nvim sees the new words after a restart.
		- A word added in lowercase passes every case. A capitalised one, such as `Omarchy`, passes `Omarchy` and `OMARCHY` and still flags `omarchy`, so the skill adds a proper noun in its owner's case and everything else in lowercase.
		- Take a word back with `zug` on it, or `:spellundo <word>`.
	- ## What draws the underlines and diagnostics
		- | Source                               | What it marks                                                                                                                | Hide it      |
		  | ------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------- | ------------ |
		  | Vim `spell`                          | Misspelled words, with an undercurl                                                                                          | `<leader>us` |
		  | `lsg` diagnostics                    | Missing block refs, duplicate `id::`, missing embedded pages, missing assets, a wrong weekday on `SCHEDULED:` or `DEADLINE:` | `<leader>ud` |
		  | markdownlint-cli2, through nvim-lint | Markdown style rules, such as MD058 blanks around tables and MD060 table column style                                        | `<leader>ud` |
		- Diagnostics start hidden: the config calls `vim.diagnostic.enable(false)` at startup. The statusline still counts them.
		- `<leader>ud` shows or hides every diagnostic source at once, in every buffer. See [[LazyVim/Keyshort/UI/Toggle]].
		- No spelling language server runs. harper-ls, ltex, cspell, codespell and typos aren't configured, so Vim's `spell` is the only thing that checks words.
		- `<leader>un` dismisses the notifications on screen; `<leader>n` lists their history.
		- Commands for what has no key:
			- Diagnostics in this buffer only: `:lua vim.diagnostic.enable(not vim.diagnostic.is_enabled({ bufnr = 0 }), { bufnr = 0 })`
			- markdownlint only: `:lua vim.diagnostic.enable(false, { ns_id = require("lint").get_namespace("markdownlint-cli2") })`
	- ## Ignore what isn't a spelling error
		- **Vim `spell`**: `zg` on each word, such as a name or a tag, adds it to the word list above; `<leader>az` adds every real word on the page. For a page full of URLs or properties, `<leader>us` turns spell off in that window; it comes back when the buffer is opened again.
		- **markdownlint-cli2**: the garden's `.markdownlint.yaml` turns off the rules that report Logseq's own format: MD007, MD009, MD010, MD013, MD022, MD041 and MD047. A rule that should stay quiet on every page is turned off there too.
		- **`lsg`**: each finding is a real link or date problem, and the server has no ignore list. `<leader>ca` offers its fixes, see [[LazyVim/Keyshort/Code Action]]:
			- "Create the page …" on a link to a page that has no file.
			- "Write the weekday …" on a `SCHEDULED:` or `DEADLINE:` date whose weekday is wrong.
			- No code action adds a word to a dictionary.
	- ## Jump between diagnostics
		- Press `<leader>ud` first, since diagnostics start hidden. More on [[LazyVim/Keyshort/Diagnostic]].
		- | Key          | Action                                     |
		  | ------------ | ------------------------------------------ |
		  | `]d` / `[d`  | Next / previous diagnostic                 |
		  | `]e` / `[e`  | Next / previous error                      |
		  | `]w` / `[w`  | Next / previous warning                    |
		  | `]D` / `[D`  | Last / first diagnostic in the buffer      |
		  | `<leader>cd` | Diagnostics on the cursor line, in a float |
		  | `<leader>sD` | Picker of this buffer's diagnostics        |
		  | `<leader>xX` | This buffer's diagnostics in Trouble       |
	- ## Move by heading and block
		- | Key          | Action                                                                                                   |
		  | ------------ | -------------------------------------------------------------------------------------------------------- |
		  | `gO`         | The page's headings in a location list; Enter jumps                                                      |
		  | `<leader>ss` | Picker of the page's block outline, from `lsg`                                                           |
		  | `<leader>sS` | Find a page or journal by a fuzzy name                                                                   |
		  | `<leader>cs` | Symbol tree in Trouble                                                                                   |
		  | `zj` / `zk`  | Start of the next fold / end of the previous fold, a fold being a block that spans several lines         |
		  | `[z` / `]z`  | Start / end of the open fold the cursor is in                                                            |
		  | `]]` / `[[`  | Next / previous place naming the page, block or property under the cursor; `Alt+n` / `Alt+p` do the same |
		- `]]` and `[[` come from [[nvim/Plugin/snacks.nvim/Words]] and the server's [[nvim/LSP/documentHighlight]]. In visual mode they search for a `#` heading at the start of a line, so they skip Logseq's `- # Heading` lines.
		- `gO`: [[nvim/Keyshort/Outline/Show the Buffer Outline]]
	- ## Fold blocks
		- Folds come from the `lsg` folding ranges, with `foldexpr=v:lua.vim.lsp.foldexpr()`: one fold per block that spans more than one line, and one for the page properties. `foldlevel=99`, so a page opens with every block expanded.
		- | Key         | Action                                                      |
		  | ----------- | ----------------------------------------------------------- |
		  | `za` / `zA` | Toggle the fold under the cursor / and every fold inside it |
		  | `zo` / `zc` | Open / close one fold                                       |
		  | `zO` / `zC` | Open / close the fold and every fold inside it              |
		  | `zM` / `zR` | Close / open every fold in the buffer                       |
		  | `zi`        | Turn folding off and on, keeping which folds were closed    |
		- More on [[vim/Keyshort/Fold]], [[nvim/LSP/foldingRange]] and [[nvim/Q/How can I quickly collapse and expand a block in nvim?]]
	- ## Follow links
		- | Key                 | Action                                                                                                  |
		  | ------------------- | ------------------------------------------------------------------------------------------------------- |
		  | `gd`                | Open what a link, tag, block ref, embed or property value names; on a planning date, that day's journal |
		  | `K`                 | Preview the page or block a link names, in a hover                                                      |
		  | `gr`                | Every place that names the page or block under the cursor; in plain text, the links to this page        |
		  | `Ctrl+o` / `Ctrl+i` | Back / forward                                                                                          |
		  | `gx`                | Open a URL in the browser                                                                               |
		  | `<leader>cr`        | Rename the page or property key under the cursor across the garden                                      |
		- More on [[LazyVim/Keyshort/LSP/Navigation]], [[nvim/Keyshort/Open/Open URL or Filepath Under Cursor]] and [[LazyVim/Q/In LazyVim, how can I open a Markdown link with a keyboard shortcut?]]
	- ## View the page while writing
		- | Key          | Action                                                                                                        |
		  | ------------ | ------------------------------------------------------------------------------------------------------------- |
		  | `<leader>uw` | Toggle soft wrap; `wrap` and `linebreak` are on by default                                                    |
		  | `<leader>uc` | Toggle conceal off, which shows the raw link brackets and markup, and back on; pages open at `conceallevel=3` |
		  | `<leader>um` | Toggle in-buffer rendering, with [[nvim/Plugin/render-markdown.nvim]]                                         |
		  | `<leader>uz` | Toggle Zen mode, with [[nvim/Plugin/snacks.nvim/Zen]]                                                         |
		  | `<leader>uZ` | Toggle zoom on this window                                                                                    |
		  | `<leader>cp` | Preview in the browser, with markdown-preview.nvim                                                            |
	- ## Gaps
		- The keys `lsg` adds in `lua/plugins/logseq-gardener.lua` don't load. That file and `lua/plugins/lsp.lua` each give nvim-lspconfig an `init` function, and lazy.nvim keeps only the last one, the one in `lsp.lua`. The missing keys and features:
			- `<leader>jj`, `<leader>jt`, `<leader>jy`, `]j` and `[j` for journals; `<leader>yr` and `<leader>ye` to copy a block reference or embed; `<leader>t` for the next task state; `<leader>pa`, `<leader>pb` and `<leader>pc` for priority; `<leader>cu` for unlinked references. The `:Lsg…` commands are missing too.
			- `Tab` and `Shift+Tab` in insert and visual mode jump in a snippet or insert a tab, and indent no block.
			- `Alt+j` and `Alt+k` move one line and leave a block's children behind.
			- `gq` runs LazyVim's formatter, prettier, in place of the block-aware wrap.
			- Blocks written `collapsed:: true` open expanded.
		- No key hides diagnostics in one buffer or from one source; the commands above do it.
		- Spell has no garden-wide way to skip URLs, `#tags`, property lines or block-ref ids.
