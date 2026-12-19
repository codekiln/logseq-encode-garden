logseq-entity:: [[Logseq/Entity/Question]]

- # How do I indent one block in [[lsg]] without indenting the blocks under it?
	- Asked [[2026-12-19 Sat]], adding a block in the middle of a page in [[LazyVim]]: "`o` … creates a new root level or same level bullet, and if I try to indent it, it indents all the children. … essentially it treats 'adding a bullet to the middle of a page' as 'creating a new parent of everything below'."
	- ## [[AI Answer]]
		- **Short answer:** in normal mode press `>>` to indent just the line the cursor is on, and `<<` to outdent it; in insert mode, `<C-t>` and `<C-d>` do the same. Tab and Shift+Tab always move a block together with its children, as they do in Logseq.
		- ## Why `o` gave you a new parent
			- That part was a bug in lsg: `o` or Enter on a block that has children wrote the new block at the block's own level, between the block and its children, so the children became the new block's children. [logseq-gardener#1224 · o and Enter on a block with children make the new block the parent of those children](https://github.com/codekiln/logseq-gardener/issues/1224) describes it, and [logseq-gardener#1226 · start a block's first child from o and Enter](https://github.com/codekiln/logseq-gardener/pull/1226) fixes it.
			- With the fix, `o` on a block with children starts the block's first child, as Logseq's Enter does. Logseq makes the new block a sibling only when the block has no children or is collapsed ([editor.cljs#L428-L453](https://github.com/logseq/logseq/blob/0.10.15/src/main/frontend/handler/editor.cljs#L428-L453)). In lsg, `o` on a closed fold likewise writes the new block after the fold, at the folded block's level.
			- `o` on a block without children, like `- [[codekiln]]` on your page, already wrote a sibling, and Tab then indented only that new block, because it had no children yet.
		- ## The keys
			- | Key | Mode | Moves | Mnemonic |
			  |---|---|---|---|
			  | `>>` | normal | the cursor's line one level in | the arrows point right, the way the line moves |
			  | `<<` | normal | the cursor's line one level out | the arrows point left |
			  | `<C-t>` | insert | the cursor's line one level in | **T** for **T**ab; Vim's help gives no mnemonic |
			  | `<C-d>` | insert | the cursor's line one level out | **D** for **d**edent |
			  | `<Tab>` | insert | the block with its children one level in | Logseq's Tab |
			  | `<S-Tab>` | insert | the block with its children one level out | Logseq's Shift+Tab |
			  | `<A-j>`, `<A-k>` | normal, insert | the block with its children down or up past the next block | `j` and `k` are down and up |
			- These are Vim's own keys: lsg sets tabs for indenting (`noexpandtab`, `shiftwidth=0`), so each press adds or removes one tab, the way Logseq writes a level.
		- ## What happens to the blocks under it
			- `>>` on a block with children moves only that block's line, so its children stay where they were and now sit beside it, as its siblings under the block above. That is usually what you want when you meant to indent one block.
			- `<<` on a block with children leaves the children two tabs deeper than the block, so the file skips a level. Use Shift+Tab there instead, which outdents the block with its children.
			- A block written on more than one line, such as a block with properties, needs all its own lines moved: select them with `V` and press `>` or `<`, leaving the children out of the selection.
		- ## What Logseq itself offers
			- Logseq 0.10.15 has no key that indents one block without its children. Tab and Shift+Tab both run `indent-outdent-blocks`, which moves each block with its children ([core.cljs#L802-L853](https://github.com/logseq/logseq/blob/0.10.15/src/main/frontend/modules/outliner/core.cljs#L802-L853)); in Logseq you would outdent the children first and then indent the block.
			- Moving one block without its children is the same: Logseq's `mod+shift+up` and `mod+shift+down`, which lsg's `<A-k>` and `<A-j>` follow, move the children too. In lsg a one-line block with no properties can move alone with Vim's `dd` and `p`.
