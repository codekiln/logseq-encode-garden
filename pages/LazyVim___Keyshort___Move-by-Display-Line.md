logseq-entity:: [[Logseq/Entity/Keyshort]], [[Logseq/Entity/Card]]
see-also:: [[vim/Keyshort/Move by Display Line]], [[vim/Keyshort/Move-by-Logical-Line]], [[LazyVim/Q/How-do-I-move-down-a-logical-line-when-j-moves-by-visual-line]]

- [[Keyshort]] [[LazyVim]] [[LazyVim/Keyshort]]
	- **Move down or up one display (screen) line on a wrapped line** [[Card]]
		- Shortcut: `j` down, `k` up, with no count
		- Description: LazyVim maps `j`, `k`, `<Down>` and `<Up>` in Normal and Visual mode to `v:count == 0 ? 'gj' : 'j'`, so a bare `j` acts as `gj`. Any count, even `1j`, makes it a logical-line move again.
	- [[My Note]]
		- Operator-pending mode isn't mapped, so `dj` and `yj` still take two whole lines.
		- Source: [keymaps.lua:8-11](https://github.com/LazyVim/LazyVim/blob/855de2264b7522ee0946c75127acc2ddca674e1b/lua/lazyvim/config/keymaps.lua#L8-L11), at `855de226`.
