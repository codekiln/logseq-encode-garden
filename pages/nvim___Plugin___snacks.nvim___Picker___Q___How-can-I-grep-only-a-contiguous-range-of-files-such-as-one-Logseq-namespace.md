logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Tutorial/Search-for-a-Phrase-Across-Files/Q/How-does-the-picker-split-the-phrase-from-the-extra-rg-arguments]], [[Logseq/Namespace]]

- # Is there a way I can look at the filesystem and quickly select some contiguous files that are next to each other and [[rg]] grep just in those files?
	- [[Logseq/Namespace]] pages always sort next to each other on disk, because every page in a namespace shares one file-name prefix: `LazyVim/Q/…` is `pages/LazyVim___Q___….md`.
	- Filed under the picker because the [[nvim/Plugin/snacks.nvim/Explorer]] is a snacks picker source too: selection, the grep source and the extra `rg` arguments are all the [[nvim/Plugin/snacks.nvim/Picker]]'s, in any LazyVim or plain snacks setup.
	- ## [[AI Answer]]
		- **Short answer:** for a namespace, a glob is the contiguous range. Open Grep (`<leader>/`) and type the phrase, then ` -- -g ` and the prefix with a `*`, without quotes: `snacks -- -g LazyVim___Q___*`. For any other run of files, select them in the explorer with `V`, `j`, `<Tab>`; snacks has no built-in action that greps the selection, but a five-line custom action does.
		- **The glob route**
			- The text after ` -- ` goes to `rg` as extra arguments, so `-g LazyVim___Q___*` is [[rg/-g]] with that glob.
			- Leave the glob unquoted. The picker runs `rg` without a shell, so nothing expands the `*`, and it keeps quote characters in the token: `-g 'LazyVim___Q___*'` reaches `rg` with the quotes and matches nothing.
			- A glob without a `/` matches the file name in any folder, so `LazyVim___Q___*` works from the garden root or from `pages/`.
			- Pick the glob for the range you want:
				- `-g LazyVim___Q___*` — only the direct `LazyVim/Q/…` pages.
				- `-g LazyVim___*` — the whole namespace at any depth, but not the `LazyVim.md` page itself.
				- `--iglob Yazi___*` — ignore case, for namespaces whose files differ in case, such as `yazi___…` and `Yazi___…`.
		- **The explorer selection route**
			- In the explorer (`<leader>e`), files sort by name, so a namespace is one run of rows. Put the cursor on the first row, press `V`, move with `j` to the last row, then press `<Tab>`. `<Tab>` in Visual mode toggles the selection of every row in the range.
			- The same works in the list of any picker, such as Find Files (`<leader>ff`). There the list is sorted by match score, not by name, so the rows are not in order. Type the prefix, such as `LazyVim___Q___`, and press `<c-a>` (`select_all`) instead.
			- No built-in action greps the selection. The explorer's `<leader>/` (`picker_grep`) greps the folder of the row under the cursor and ignores the selection.
			- `Snacks.picker.grep({ dirs = … })` accepts files as well as folders: it appends each path to the `rg` command, and `rg` searches a named file directly.
			- **Optional config: a grep-selected action.** This adds `<leader>s/` to the explorer list.
				- ~~~lua
				  -- ~/.config/nvim/lua/plugins/snacks-grep-selected.lua
				  return {
				    "folke/snacks.nvim",
				    opts = {
				      picker = {
				        actions = {
				          grep_selected = function(picker)
				            local paths = {}
				            for _, item in ipairs(picker:selected({ fallback = true })) do
				              paths[#paths + 1] = Snacks.picker.util.path(item)
				            end
				            Snacks.picker.grep({ dirs = paths })
				          end,
				        },
				        sources = {
				          explorer = {
				            win = { list = { keys = {
				              ["<leader>s/"] = { "grep_selected", mode = { "n", "x" } },
				            } } },
				          },
				        },
				      },
				    },
				  }
				  ~~~
				- With nothing selected it greps the row under the cursor, which can be a folder.
				- Add the same `keys` entry under `sources.files` to use it from Find Files.
		- **Already in LazyVim: grep open buffers.** In Find Files, select files with `<Tab>`, press `<CR>` to open them all, then `<leader>sB` (Grep Open Buffers). This works for files that aren't next to each other, but it leaves the files open as buffers.
		- **Sources and test**
			- Source: snacks.nvim at commit `c3c86b1f` (2026-12-11). In [lua/snacks/picker/source/grep.lua](https://github.com/folke/snacks.nvim/blob/c3c86b1f/lua/snacks/picker/source/grep.lua), `get_cmd` appends `opts.dirs` to the `rg` arguments as paths. In [lua/snacks/picker/core/list.lua](https://github.com/folke/snacks.nvim/blob/c3c86b1f/lua/snacks/picker/core/list.lua), `M:select` selects every row between the `'<` and `'>` marks when called from Visual mode. In [lua/snacks/picker/util/init.lua](https://github.com/folke/snacks.nvim/blob/c3c86b1f/lua/snacks/picker/util/init.lua), `M.parse` splits the input at ` -- ` and keeps quote characters in each token. In [lua/snacks/picker/actions.lua](https://github.com/folke/snacks.nvim/blob/c3c86b1f/lua/snacks/picker/actions.lua), `picker_grep` uses only the cursor row's folder.
			- Test: headless Neovim 0.13.0 with LazyVim, ripgrep 16.0.0, in `pages/` of this garden, 2026-12-21.
				- In the explorer, `V4j<Tab>` from the first `LazyVim___Q___` row selected those five pages, and the `grep_selected` action above found 94 matches for `the`, all in those five files.
				- In Find Files filtered to `LazyVim___Q___How-do-I`, `ggVjj<Tab>` selected three files, in score order.
				- `snacks -- -g LazyVim___Q___*` returned 107 matches in 27 files, none outside the namespace. `snacks -- -g 'LazyVim___Q___*'` returned none.
