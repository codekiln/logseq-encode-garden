logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[vim/Q/How can I yank the path to the currently open vim buffer's file?]], [[LazyVim/Q/Is-there-a-shortcut-to-show-or-copy-the-current-files-path-relative-to-the-git-root]]

- # Why doesn't `y` in [[nvim]] ([[LazyVim]]) show a `p` entry to yank the current file's path?
	- Asked [[2026-12-27 Sun]].
	- ## [[AI Answer]]
		- **Short answer:** `yp` is mapped in codekiln's config and copies the file's absolute path, but it only fires when `p` follows `y` within 300 ms. After that, `y` has become the yank operator, and the popup that appears is [[nvim/Plugin/which-key.nvim]]'s list of motions and text objects for an operator. `p` is neither, so the list has no `p`, and pressing it then cancels the yank and copies nothing.
		- **What happens key by key**
			- `yp` is a Normal-mode mapping, "Yank current buffer path", in [codekiln/dotfiles `chezmoi/dot_config/nvim/lua/config/keymaps.lua` lines 3–13](https://github.com/codekiln/dotfiles/blob/59f982f8d53d6eafadc784ca7a4c117ea31524ba/chezmoi/dot_config/nvim/lua/config/keymaps.lua#L3-L13). It writes the path to the `+` (system clipboard) and `"` registers.
			- which-key opens its popup in Normal mode only for the prefixes it has made into triggers. Of the single lowercase letters it makes triggers only of `g` and `z` ([which-key.nvim `lua/which-key/buf.lua` lines 22–38](https://github.com/folke/which-key.nvim/blob/3aab2147e74890957785941f0c1ad87d0a44c15a/lua/which-key/buf.lua#L22-L38)), so `y` stays an ordinary Neovim key and which-key never lists what can follow it in Normal mode.
			- Neovim itself then waits for the rest of a mapping that starts with `y`. LazyVim sets [`timeoutlen`](https://neovim.io/doc/user/options.html#'timeoutlen') to 300 ms ([LazyVim `lua/lazyvim/config/options.lua` line 108](https://github.com/LazyVim/LazyVim/blob/3160cd5e6ad979e7da9130e5b96e32e25ace771b/lua/lazyvim/config/options.lua#L108)). A `p` inside that time runs `yp`.
			- With no `p` in time, `y` starts the yank operator and Neovim enters Operator-pending mode. which-key shows its popup on that mode change ([`lua/which-key/state.lua` lines 91–119](https://github.com/folke/which-key.nvim/blob/3aab2147e74890957785941f0c1ad87d0a44c15a/lua/which-key/state.lua#L91-L119)), filled from Operator-pending mappings and its motion and text-object presets. `yp` is a Normal-mode mapping, so it isn't among them.
		- **Ways to copy a path in this setup**
			- `yp`, typed as one quick chord: the absolute path, to the clipboard and the unnamed register.
			- `y` on a file in the [[nvim/Plugin/snacks.nvim/Explorer]] (`<leader>e`): the absolute path of that file, or of each selected file ([snacks.nvim `lua/snacks/explorer/actions.lua` lines 129–141](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/explorer/actions.lua#L129-L141)).
			- `<leader>gY` "Git Browse (copy)": the file's URL on GitHub ([LazyVim `lua/lazyvim/config/keymaps.lua` lines 181–183](https://github.com/LazyVim/LazyVim/blob/3160cd5e6ad979e7da9130e5b96e32e25ace771b/lua/lazyvim/config/keymaps.lua#L181-L183)).
			- `:let @+ = expand('%:p')` for the absolute path, or `expand('%:.')` for the path relative to Neovim's working directory.
			- In a Logseq garden page, `\yp` copies the page's Logseq name: [[lsg/Q/Is-there-a-quick-way-in-lsg-Neovim-to-yank-the-Logseq-namespace-path-of-the-current-page]].
		- **Checked** on [[2026-12-27 Sun]] in a headless Neovim 0.13.0 running the deployed config, with the clipboard replaced by a stand-in so the real one stayed untouched:
			- `:verbose nmap yp` reports `<Lua: ~/.config/nvim/lua/config/keymaps.lua:4>` "Yank current buffer path". `yp` has no Operator-pending mapping.
			- which-key's Normal-mode triggers included `g`, `z`, `<Space>`, `[`, `]` and `<C-W>`, and no `y`.
			- `y`, a 900 ms wait: mode `no` (Operator-pending), which-key showing 37 entries from `$` to `}`, none of them `p`. Then `p`: back to Normal mode, clipboard unchanged.
			- `yp` with no pause: the clipboard held the file's absolute path.
		- **The smallest change that would list it** — a mapping under `<leader>`, which is a which-key trigger: the popup lists the key and waits as long as it takes. `<leader>y` is unmapped today. This addition to `keymaps.lua` passed the same headless check and leaves `yp` in place:
			- ```lua
			  -- <leader>yp / <leader>yr: copy the buffer's path, absolute or relative to its git root.
			  local function yank_path(relative)
			    return function()
			      local path = vim.api.nvim_buf_get_name(0)
			      if path == "" or vim.bo.buftype ~= "" then
			        return vim.notify("No file path for current buffer", vim.log.levels.WARN)
			      end
			      if relative then
			        local root = Snacks.git.get_root(path)
			        path = root and vim.fs.relpath(root, path) or vim.fn.fnamemodify(path, ":.")
			      end
			      vim.fn.setreg("+", path)
			      vim.fn.setreg('"', path)
			      vim.notify("Yanked path: " .. path)
			    end
			  end
			  vim.keymap.set("n", "<leader>yp", yank_path(false), { desc = "Yank File Path" })
			  vim.keymap.set("n", "<leader>yr", yank_path(true), { desc = "Yank File Path from Git Root" })
			  ```
			- `<leader>y` then mirrors [[lsg]]'s `\y` copy group, where `\yp` is the page name, and `<leader>yr` answers [[LazyVim/Q/Is-there-a-shortcut-to-show-or-copy-the-current-files-path-relative-to-the-git-root]]. Nothing in the dotfiles has changed; this is a proposal for codekiln.
