- # nvim Cheat Sheet
	- [[LazyVim]] with codekiln's dotfiles. `<leader>` and `<localleader>` are both `Space`. `<leader>sk` searches every keymap by name, and [[LazyVim/Doc/Keymaps]] lists LazyVim's defaults.
	- ## Moving around
		- | Key                 | Action                                          |
		  |---------------------|-------------------------------------------------|
		  | `j` / `k`           | Down / up one screen line in a wrapped paragraph |
		  | `w` / `b` / `e`     | Next word / previous word / end of word         |
		  | `0` / `^` / `$`     | Line start / first character / line end         |
		  | `{` / `}`           | Previous / next paragraph                       |
		  | `gg` / `G`          | Top / bottom of the file                        |
		  | `Ctrl+d` / `Ctrl+u` | Half a page down / up                           |
		  | `s` + two letters   | Flash: jump to any visible match                |
		  | `Ctrl+o` / `Ctrl+i` | Back / forward through jumps                    |
		- [[nvim/Plugin/flash.nvim]]
	- ## Editing text and lists
		- | Key                 | Action                                          |
		  |---------------------|-------------------------------------------------|
		  | `i` / `a` / `A`     | Insert before cursor / after cursor / at line end |
		  | `o` / `O`           | New line below / above                          |
		  | `ciw` / `ci"`       | Change the word / the text inside quotes        |
		  | `dd` / `yy` / `p`   | Delete line / copy line / paste                 |
		  | `u` / `Ctrl+r`      | Undo / redo                                     |
		  | `.`                 | Repeat the last change                          |
		  | `>>` / `<<`         | Indent / outdent the line                       |
		  | `>` / `<` in visual | Indent / outdent and keep the selection         |
		  | `Alt+j` / `Alt+k`   | Move the line or selection down / up            |
		  | `gsa` + motion + char | Surround, e.g. `gsaiw` then a backtick         |
		  | `gsd` / `gsr` + char | Delete / replace the surrounding char          |
		  | `gcc`               | Toggle an HTML comment on the line              |
		  | `Ctrl+s`            | Save                                            |
		- [[LazyVim/plugins/extras/coding/mini-surround]]
	- ## Search and replace
		- | Key                 | Action                                          |
		  |---------------------|-------------------------------------------------|
		  | `/text` / `?text`   | Search forward / backward                       |
		  | `n` / `N`           | Next / previous match                           |
		  | `*`                 | Search for the word under the cursor            |
		  | `:%s/old/new/gc`    | Replace in the file, asking at each match       |
		  | `<leader>sb`        | Pick a line in this buffer                      |
		  | `<leader>/`         | Grep the project                                |
		  | `<leader>sw`        | Grep the word or selection                      |
		  | `<leader>sr`        | Search and replace across files (grug-far)      |
		  | `<leader>sR`        | Reopen the last picker                          |
		- [[LazyVim/Keyshort/Search]], [[LazyVim/Tutorial/Search for a Phrase Across Files]], [[nvim/Plugin/grug-far.nvim]]
	- ## Buffers and windows
		- | Key                 | Action                                          |
		  |---------------------|-------------------------------------------------|
		  | `Shift+h` / `Shift+l` | Previous / next buffer                        |
		  | `<leader>,`         | Pick an open buffer                             |
		  | `<leader>bb`        | Switch to the other buffer                      |
		  | `<leader>bj`        | Jump to a buffer by letter                      |
		  | `<leader>bd` / `<leader>bo` | Close this buffer / close the others    |
		  | `<leader>-`         | Split below                                     |
		  | `Ctrl+h/j/k/l`      | Go to the window left / below / above / right   |
		  | `<leader>wd`        | Close the window                                |
		  | `<leader>wm`        | Zoom the window                                 |
		- `<leader>|` splits right.
		- [[LazyVim/Keyshort/Buffer]], [[LazyVim/Keyshort/Window/Split]], and [[tmux/Cheat Sheet]] for panes outside nvim.
	- ## Files and pickers
		- | Key                 | Action                                          |
		  |---------------------|-------------------------------------------------|
		  | `<leader><space>`   | Find a file in the project                      |
		  | `<leader>fF`        | Find a file under the working directory         |
		  | `<leader>fr`        | Recent files                                    |
		  | `<leader>fn`        | New file                                        |
		  | `<leader>e`         | File explorer                                   |
		  | `yp`                | Copy the buffer's file path (codekiln's)        |
		  | `<leader>sk`        | Search keymaps                                  |
		- [[LazyVim/Keyshort/Explorer]], [[LazyVim/Picker/File]]
	- ## Following links
		- | Key                 | Action                                          |
		  |---------------------|-------------------------------------------------|
		  | `gx`                | Open the URL or path under the cursor in its app |
		  | `gf`                | Edit the file path under the cursor in nvim     |
		  | `gd`                | Go to the page or file a link names             |
		  | `gr`                | List the places that link here                  |
		  | `K`                 | Preview the link target in a hover              |
		  | `Ctrl+o`            | Back to where you followed the link from        |
		- `gd`, `gr` and `K` need a language server: Marksman in an Obsidian vault, `lsg lsp` in a Logseq garden.
		- [[nvim/Keyshort/Open/Open URL or Filepath Under Cursor]], [[LazyVim/Keyshort/LSP/Navigation]], [[LazyVim/Q/In LazyVim, how can I traverse wiki links in an Obsidian knowledge garden?]]
	- ## Outline and folds
		- | Key                 | Action                                          |
		  |---------------------|-------------------------------------------------|
		  | `gO`                | Outline of the headings; Enter jumps            |
		  | `<leader>ss`        | Pick a heading                                  |
		  | `<leader>cs`        | Headings in a side panel (Trouble)              |
		  | `za`                | Toggle the fold under the cursor                |
		  | `zc` / `zo`         | Close / open the fold                           |
		  | `zM` / `zR`         | Close / open every fold                         |
		- [[nvim/Keyshort/Outline/Show the Buffer Outline]], [[nvim/Q/How can I quickly collapse and expand a block in nvim?]]
	- ## Markdown view
		- | Key                 | Action                                          |
		  |---------------------|-------------------------------------------------|
		  | `<leader>um`        | Toggle rendered Markdown                        |
		  | `<leader>cp`        | Preview in the browser                          |
		  | `<leader>uw`        | Toggle line wrap (on by default)                |
		  | `<leader>us`        | Toggle spell check                              |
		  | `<leader>ud`        | Toggle diagnostics (off at startup)             |
		- Markdown never formats on save; `<leader>cf` formats on request.
		- [[LazyVim/Keyshort/UI/Toggle]], [[nvim/Plugin/render-markdown.nvim]]
	- ## In a Logseq garden only
		- These keys exist in a Markdown file under a folder that holds `logseq/config.edn`.
		- | Key                 | Action                                          |
		  |---------------------|-------------------------------------------------|
		  | `Tab` / `Shift+Tab` | Indent / outdent the block with its children    |
		  | `Alt+j` / `Alt+k`   | Move the block with its children                |
		  | `o` / Enter         | Start a new `- ` block                          |
		  | `<leader>jj`        | Today's journal                                 |
		  | `<leader>jy` / `<leader>jt` | Yesterday's / tomorrow's journal        |
		  | `[j` / `]j`         | Previous / next journal                         |
		  | `<leader>yr`        | Copy a reference to the block                   |
		  | `<leader>t`         | Cycle TODO, DOING, DONE                         |
		  | `<leader>pa`        | Priority A (`pb`, `pc` for B, C)                |
		  | `<leader>cu`        | Unlinked references in the quickfix list        |
		  | `gq`                | Wrap long blocks                                |
		- Folds follow blocks, and a block with `collapsed:: true` opens closed.
	- ## Git
		- `<leader>gg` opens Lazygit, and `<leader>gR` opens a tuicr review of the working tree.
		- [[LazyVim/Keyshort/Git]], [[LazyVim/Keyshort/Git/Open tuicr review (working tree)]]
