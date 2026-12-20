logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LV4AD/Ch/03 Getting Around/07 Line Targets]]

- # It's possible to select a line in [[vim]] with `0v$`. Is there a way to do that in fewer keystrokes?
	- ## [[AI Answer]]
		- **Short answer:** press `V` (Shift and `v`). It selects the whole line in one keystroke, wherever the cursor sits on it. `3V` or `V` then `j` `j` takes more lines.
		- **`V` and `0v$` are not quite the same selection.**
			- `V` is linewise. An operator on it works on whole lines: `Vy` yanks the line the way `yy` does, and `Vd` deletes it the way `dd` does. You rarely need the selection at all for those, since `yy`, `dd` and `cc` act on the line directly.
			- `0v$` is characterwise, and in Visual mode `$` goes one past the last character, so the selection takes in the line break too. A yank of it pastes as text inside a line, not as a line of its own.
		- **When you want the text without the line break**, such as to surround it with backticks or paste it inside another line, use `0vg_`. `g_` goes to the last non-blank character, so the trailing newline and spaces stay out. `^vg_` starts at the first non-blank character instead and leaves the indent out.
		- These behave the same in [[nvim]] and [[LazyVim]]; LazyVim does not rebind `V`, `$` or `g_`.
		- [[Answer/Official]] from the Neovim help shipped with NVIM v0.13.0, read on 2026-12-20:
			- `:help V` (`runtime/doc/visual.txt`): "`[count]V` Start Visual mode linewise."
			- `:help $` (`runtime/doc/motion.txt`): "In Visual mode the cursor goes to just after the last character in the line."
			- `:help g_` (`runtime/doc/motion.txt`): "To the last non-blank character of the line".
			- `:help yy` (`runtime/doc/change.txt`): "Yank [count] lines".
