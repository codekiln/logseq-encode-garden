logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/In LazyVim, how can I navigate to the next or previous git change in the current file?]], [[LazyVim/Keyshort/Git]]

- # What are the blue and green bars and red marks beside the line numbers in [[LazyVim]], and what adds them?
	- Thin blue and green bars and a small red mark appear left of the line numbers, with `+11 ~20 -8` in the statusline. Are they Git, like [[PyCharm]]'s gutter markers? How can I prove what they compare against, and do they show changes an agent made to the file?
	- ## [[AI Answer]]
		- **Short answer:** Yes, they're Git. [[nvim/Plugin/gitsigns.nvim]] compares the buffer with the file's version in the Git index (the staging area) and marks each changed line: green for added, blue for changed, red for deleted. The statusline's `+ ~ -` counts the same lines. The marks can't tell your edits from an agent's.
		- ### What draws them
			- [[LazyVim]] installs gitsigns.nvim in its core plugin list, not in an extra, and sets the bar characters. [[Answer/Official]] from [LazyVim v16.0.3 `editor.lua` lines 133–188](https://github.com/LazyVim/LazyVim/blob/v16.0.3/lua/lazyvim/plugins/editor.lua#L133-L188).
			- The marks sit in the sign column, the strip left of the line numbers. LazyVim turns it on for every window with `opt.signcolumn = "yes"` and draws the whole left strip with its own `statuscolumn`, which hands off to [[nvim/Plugin/snacks.nvim]]. See [[nvim/Option/signcolumn]].
			- snacks.nvim moves every sign whose highlight name contains `GitSign` to the right of the line numbers' strip, away from diagnostics and marks. [[Answer/Official]] from [snacks.nvim `statuscolumn.lua` lines 71–80](https://github.com/folke/snacks.nvim/blob/c3c86b1f7bd0b5da81f04d6a36b137ae50f2f44e/lua/snacks/statuscolumn.lua#L71-L80).
			- codekiln's dotfiles add nothing to this; they only pick [[Catppuccin]] as the colorscheme, which sets the colors ([codekiln/dotfiles `colorscheme.lua`](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/nvim/lua/plugins/colorscheme.lua)).
		- ### What each mark means
			- gitsigns.nvim names six kinds of sign. LazyVim replaces gitsigns' default characters with a thin bar `▎` and a small right-pointing triangle, the Nerd Font glyph U+F0DA.
			- | Kind | When | LazyVim's character | Highlight group | Color in codekiln's Neovim |
			  | --- | --- | --- | --- | --- |
			  | `add` | lines that are new | `▎` | `GitSignsAdd` | green `#a6e3a1` |
			  | `change` | lines whose text differs | `▎` | `GitSignsChange` | blue `#89b4fa` |
			  | `delete` | lines were removed below this line | triangle U+F0DA | `GitSignsDelete` | red `#f38ba8` |
			  | `topdelete` | lines were removed above line 1 | triangle U+F0DA | `GitSignsTopdelete` | red, falls back to `GitSignsDelete` |
			  | `changedelete` | the last line of a change that also removed lines | `▎` | `GitSignsChangedelete` | blue, falls back to `GitSignsChange` |
			  | `untracked` | every line of a file Git doesn't track yet | `▎` | `GitSignsUntracked` | green, falls back to `GitSignsAdd` |
			- So the red mark in the screenshot is a `delete` sign: one or more lines below it were removed. A deleted line has no line left to mark, so gitsigns marks the line above the gap.
			- gitsigns' own default characters are `┃ ┃ ▁ ▔ ~ ┆` in that order. [[Answer/Official]] from [gitsigns.nvim `doc/gitsigns.txt`, `signs`](https://github.com/lewis6991/gitsigns.nvim/blob/af9d944f1975414b5642cc189fb80af65f04d547/doc/gitsigns.txt#L805-L829) and [the highlight groups and their fallbacks](https://github.com/lewis6991/gitsigns.nvim/blob/af9d944f1975414b5642cc189fb80af65f04d547/doc/gitsigns.txt#L1279-L1308).
			- The colors come from Catppuccin Mocha. In codekiln's running Neovim, `:hi GitSignsAdd` shows `links to Added`, and `GitSignsChange` and `GitSignsDelete` link to `Changed` and `Removed`, which Catppuccin colors green, blue and red ([catppuccin `syntax.lua` lines 65–66](https://github.com/catppuccin/nvim/blob/edefef779ab08ce1a4a404713e3012b0d202bd35/lua/catppuccin/groups/syntax.lua#L65-L66)).
			- Lines you have staged with `git add` keep a mark in a dimmer color, from the `GitSignsStaged*` groups (`#537150` for staged added lines, `#445a7d` for staged changed lines). gitsigns shows staged marks by default ([`signs_staged_enable`](https://github.com/lewis6991/gitsigns.nvim/blob/af9d944f1975414b5642cc189fb80af65f04d547/doc/gitsigns.txt#L846-L851)).
		- ### What they compare against
			- By default gitsigns compares the buffer's current text with the file's version in the **index**, not with `HEAD`. [[Answer/Official]] from [gitsigns.nvim `doc/gitsigns.txt`, `base`](https://github.com/lewis6991/gitsigns.nvim/blob/af9d944f1975414b5642cc189fb80af65f04d547/doc/gitsigns.txt#L1006-L1010): "The object/revision to diff against", default index.
			- It reads the buffer, not the file on disk, so a mark appears as you type, before you save.
			- `:Gitsigns change_base HEAD` makes it compare with the last commit instead, so staged lines show again in full color. `:Gitsigns reset_base` goes back to the index. Either takes a revision such as `main` or `HEAD~1` ([`change_base`](https://github.com/lewis6991/gitsigns.nvim/blob/af9d944f1975414b5642cc189fb80af65f04d547/doc/gitsigns.txt#L384-L406)).
		- ### The statusline's `+ ~ -`
			- LazyVim's lualine `diff` part reads gitsigns' per-buffer counts, `b:gitsigns_status_dict`, so `+11 ~20 -8` means 11 lines added, 20 changed and 8 removed compared with the index ([LazyVim v16.0.3 `ui.lua` lines 139–155](https://github.com/LazyVim/LazyVim/blob/v16.0.3/lua/lazyvim/plugins/ui.lua#L139-L155)).
			- gitsigns counts only the unstaged differences. Where a change block replaces 3 lines with 5, it counts 3 changed and 2 added ([gitsigns.nvim `hunks.lua` lines 397–415](https://github.com/lewis6991/gitsigns.nvim/blob/af9d944f1975414b5642cc189fb80af65f04d547/lua/gitsigns/hunks.lua#L397-L415)).
		- ### Keys for the marked blocks
			- gitsigns calls each run of marked lines a *hunk*. LazyVim binds these in every buffer inside a Git repository ([LazyVim v16.0.3 `editor.lua` lines 159–186](https://github.com/LazyVim/LazyVim/blob/v16.0.3/lua/lazyvim/plugins/editor.lua#L159-L186)):
			- | Key | Does |
			  | --- | --- |
			  | `]h` / `[h` | next / previous hunk |
			  | `]H` / `[H` | last / first hunk |
			  | `<leader>ghp` | preview the hunk inline, showing the removed lines |
			  | `<leader>ghs` / `<leader>ghr` | stage / reset the hunk (also on a visual selection) |
			  | `<leader>ghS` / `<leader>ghR` | stage / reset the whole buffer |
			  | `<leader>ghu` | undo the last stage |
			  | `<leader>ghb` / `<leader>ghB` | blame the line / the buffer |
			  | `<leader>ghd` / `<leader>ghD` | diff against the index / against `HEAD~` |
			  | `ih` | select the hunk as a text object |
			  | `<leader>uG` | turn the marks on or off |
		- ### Can the marks tell your edits from an agent's?
			- No. gitsigns knows only two texts, the buffer and the index, and marks where they differ. A line an agent appended from outside looks exactly like a line you typed. Whoever made the change, the mark stays until the line is staged or undone.
			- To see who changed a line, use blame (`<leader>ghb`) after a commit, or the agent's own report. Previewing an agent's change before it lands in your buffer is what [codekiln/dotfiles#814 File merge request](https://github.com/codekiln/dotfiles/issues/814) proposes.
		- ### Prove it yourself
			- These steps use a throwaway repository, not a garden. Each result below is what a headless Neovim with codekiln's config showed on 2026-12-20 (NVIM v0.13.0, LazyVim v16.0.3, gitsigns.nvim `af9d944`).
			- Set up a scratch repository and open it:
				- ```bash
				  mkdir -p /tmp/gsdemo && cd /tmp/gsdemo && git init
				  printf 'one\ntwo\nthree\nfour\n' > notes.md
				  git add notes.md && git commit -m init
				  nvim notes.md
				  ```
			- To print what gitsigns sees at any step, run this in Neovim. `base` prints `nil` when it compares with the index:
				- ```vim
				  :lua print(vim.inspect(vim.b.gitsigns_status_dict))
				  :lua print(require('gitsigns.cache').cache[vim.api.nvim_get_current_buf()].git_obj.revision)
				  ```
			- | Step | What to do | Mark on the rail | Statusline |
			  | --- | --- | --- | --- |
			  | 1 | Change line 2 and don't save | blue bar on line 2 | `~1` |
			  | 2 | `:w` | blue bar on line 2, unchanged | `~1` |
			  | 3 | `:!git add notes.md` | a dim blue bar on line 2 (staged) | no counts |
			  | 4 | `:Gitsigns change_base HEAD` | bright blue bar on line 2 again | `~1` |
			  | 5 | `:Gitsigns reset_base` | dim blue bar again | no counts |
			  | 6 | `:!git commit -m edit` | no mark | no counts |
			  | 7 | In a shell, `echo 'agent line' >> /tmp/gsdemo/notes.md` | green bar on line 5 | `+1` |
			- Step 1 shows the marks follow the buffer, not the saved file. Step 3 shows they compare with the index: staging the line turns the bright mark dim and clears the count. Step 4 shows `HEAD` as the base counts staged lines as changes again.
			- Step 7 is the agent case. codekiln's Neovim reloaded the file by itself within a second, without `:checktime`, because its `'autoread'` watches files. The new line got the same green bar a typed line gets.
		- ### Find out what draws any sign
			- gitsigns' marks are extmarks, Neovim's marks that plugins attach to lines, in the `gitsigns_signs_` namespace (`gitsigns_signs_staged` for staged ones). `:Inspect` lists highlights and extmarks under the cursor, but in a test on line 2 it listed no sign, so use the commands below for signs.
			- To list every sign in the buffer with its source and highlight group:
				- ```vim
				  :lua for _, m in ipairs(vim.api.nvim_buf_get_extmarks(0, -1, 0, -1, {details = true, type = 'sign'})) do local ns = '' for n, id in pairs(vim.api.nvim_get_namespaces()) do if id == m[4].ns_id then ns = n end end print(m[2] + 1, ns, m[4].sign_text, m[4].sign_hl_group) end
				  ```
				- In the scratch repository with a changed, a deleted and an added line, it printed `2 gitsigns_signs_ ▎ GitSignsChange`, `3 gitsigns_signs_ <triangle> GitSignsDelete` and `6 gitsigns_signs_ ▎ GitSignsAdd`.
			- `:lua print(vim.inspect(vim.fn.sign_getplaced(0, {group = '*'})))` also lists them, with the group name, because Neovim 0.10 and later report extmark signs there too.
			- `:hi GitSignsChange` shows a group's color, and the Highlights picker (`<leader>sH`, from LazyVim's snacks picker) searches every highlight group by name.
			- The namespace or group name usually names the plugin. For anything else in the sign column, `:verbose set statuscolumn?` and `:verbose set signcolumn?` say which file set the column.
		- ### Compared with PyCharm
			- [[PyCharm]] and other [[JetBrains]] IDEs draw the same kind of marks in the gutter: green for added lines, blue for modified, and a gray triangle where lines were deleted. Their marks compare with the last commit, while gitsigns compares with the index unless you change its base. Clicking a PyCharm mark shows the old text, as `<leader>ghp` does here.
