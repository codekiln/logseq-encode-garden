logseq-entity:: [[Logseq/Entity/Keyshort]], [[Logseq/Entity/Card]]
see-also:: [[LazyVim/Q/Is-there-a-shortcut-to-show-or-copy-the-current-files-path-relative-to-the-git-root]]

- [[Keyshort]] [[vim]] [[vim/Keyshort]]
	- **Show the File Name and Cursor Position** [[Card]]
		- Shortcut: `Ctrl-g` ([[⌃]] + [[Key/G]])
		- Description: Prints the buffer's name, relative to the working directory for a file under it, with the cursor's line and the file's length. `:echo expand('%:.')` prints the same path alone.
	- [[My Note]]
		- The name is relative to the git root only when Neovim's working directory is the git root. See [[LazyVim/Q/Is-there-a-shortcut-to-show-or-copy-the-current-files-path-relative-to-the-git-root]].
