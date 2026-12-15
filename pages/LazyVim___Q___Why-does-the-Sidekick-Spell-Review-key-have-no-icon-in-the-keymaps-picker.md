logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/Why-doesnt-the-keymaps-picker-find-the-fold-commands]], [[Logseq/nvim/Cheat-Sheet]]

- # Why does the Sidekick Spell Review key have no icon in the [[LazyVim]] keymaps picker?
	- Asked [[2026-12-15 Tue]] after searching `spell` in the keymaps picker (`<Space>sk`). `<Space>us` Toggle Spelling has an icon in the first column, and `<Space>az` Sidekick Spell Review has a blank one.
	- ## [[AI Answer]]
		- **Short answer:** the picker borrows its icons from [[nvim/Plugin/which-key.nvim]], which picks one by matching words in the key's description. "Toggle Spelling" contains `toggle`, which has an icon. No word in "Sidekick Spell Review" has one, so the column stays blank.
		- **How the icon is chosen**
			- snacks.nvim's keymap formatter calls which-key's `require("which-key.icons").get({ keymap = k, desc = k.desc })` for each row and leaves three spaces when nothing comes back (`snacks.nvim/lua/snacks/picker/format.lua`, `M.keymap`).
			- which-key checks the user's own `icons.rules` first, then its built-in rules (`which-key.nvim/lua/which-key/icons.lua`, `M.rules`). A built-in rule matches either the plugin that owns the key or a Lua pattern in the lowercased description: `toggle`, `search`, `find`, `git`, `buffer`, `diagnostic`, a word starting `ai`, and about twenty more.
			- `Toggle Spelling` matches the `toggle` rule, which gives the yellow toggle icon. `Sidekick Spell Review` contains none of the pattern words, and sidekick.nvim has no plugin rule, so it gets no icon. The `ai` rule needs `ai` at the start of a word (`%f[%a]ai`), and `sidekick` doesn't qualify.
			- The icon only marks the kind of key. It doesn't show whether a toggle is on or off.
		- **How to give it one**
			- Add a rule to which-key's options. That rule is checked before the built-ins, and both the keymaps picker and which-key's popup use it:
				- ~~~lua
				  { "folke/which-key.nvim", opts = { icons = { rules = {
				    { pattern = "spell", icon = "󰓆", color = "green" },
				  } } } }
				  ~~~
			- A `{ "<leader>az", icon = … }` entry passed to `wk.add` sets the icon in which-key's popup only. The picker looks icons up from the raw keymap and the rules, not from which-key's own key list.
		- **The which-key popup was never blank.** When a key has no icon of its own, the popup shows its group's icon, so `<leader>az` showed the AI icon of `<leader>a`. Only the keymaps picker has no such fallback.
		- **Fixed** [[2026-12-15 Tue]] by [Give spell keys a which-key icon (#496) · PR #498 · codekiln/dotfiles](https://github.com/codekiln/dotfiles/pull/498), which adds the `spell` rule above in `lua/plugins/which-key.lua`. Now `<leader>az` shows `󰓆` in both places.
			- In the keymaps picker, Toggle Spelling also changes from the yellow toggle icon to `󰓆`, because a user rule is checked before the built-in `toggle` rule. In the which-key popup it keeps snacks.nvim's on/off toggle icon, which snacks sets on the mapping itself.
