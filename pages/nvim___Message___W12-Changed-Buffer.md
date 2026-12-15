logseq-entity:: [[Logseq/Entity/Term]]

- # W12: file changed on disk while the buffer has unsaved edits
	- The warning [[nvim]] shows when a file changes on disk, written by another program such as an AI agent or `git`, while its buffer holds edits that haven't been saved. Neovim stops and waits for one key:
		- ~~~
		  W12: Warning: File "notes.md" has changed and the buffer was changed in Vim as well
		  [O]K, (L)oad File, Load File (a)nd Options:
		  ~~~
	- **`o` — OK** keeps the buffer as it is and ignores the change on disk. The next `:w` then asks whether to overwrite the file.
	- **`l` — Load File** replaces the buffer with the file on disk, dropping the unsaved edits. `u` brings them back.
	- **`a` — Load File and Options** does the same as `l` and also reloads options such as line endings.
	- None of the three keeps both sets of changes. A merge needs a recipe: [[LazyVim/Q/How-can-I-merge-changes-an-AI-agent-saved-to-a-file-with-my-unsaved-edits-in-Neovim]].
	- Since Neovim 0.13, `'autoread'` watches files, so the warning can appear a second after the file changes, in the middle of typing, and the next key typed answers it. A buffer with no unsaved edits reloads without asking.
	- `:help W12` documents it.
