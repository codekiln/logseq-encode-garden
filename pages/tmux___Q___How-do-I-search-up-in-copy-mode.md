logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[tmux/Mode/Copy]], [[tmux/Option/mode-keys]], [[tmux/Keyshort/Copy Mode]], [[tmux/Cheat Sheet]]

- # How do I search up in [[tmux]] copy mode?
	- ## [[AI Answer]]
		- **Short answer:** in copy mode press `?`, type the text, and press `Enter`. The cursor jumps to the nearest match above it. `n` keeps going up; `N` goes back down.
		- ### The keys
			- | Key in copy mode | Command | What it does |
			  |---|---|---|
			  | `?` | `search-backward` | Prompts `(search up)` and jumps to the nearest match above the cursor |
			  | `/` | `search-forward` | Prompts `(search down)` and jumps to the nearest match below the cursor |
			  | `n` | `search-again` | Repeats the last search in the same direction |
			  | `N` | `search-reverse` | Repeats the last search in the opposite direction |
			  | `#` | `search-backward` | Searches up for the word under the cursor, with no prompt |
			  | `*` | `search-forward` | Searches down for the word under the cursor, with no prompt |
			- `n` and `N` follow the key that started the search. After `?`, `n` goes up and `N` goes down. After `/`, `n` goes down and `N` goes up.
			- `wrap-search` is `on` by default, so a search that passes the top of the history wraps around to the bottom.
			- These are stock `copy-mode-vi` bindings. The dotfiles' `tmux.conf` sets `mode-keys vi`, which selects that key table, and adds no search bindings of its own. `tmux list-keys -T copy-mode-vi` lists them on a running server.
		- ### From the shell to a search up
			- With no extra binding it takes `prefix [` (`Ctrl-b [`) to enter copy mode, then `?`.
			- A binding can do both in one step. `prefix C-r` is unbound in stock tmux and in the dotfiles, and `C-r` is the key that searches history backward in a shell.
			- ~~~tmux
			  bind-key C-r copy-mode \; send-keys ?
			  ~~~
			- `prefix ?` would be the obvious choice, but stock tmux binds it to `list-keys -N`, the key help.
		- ### Incremental search
			- The vi `?` and `/` prompts search only when you press `Enter`. tmux has incremental commands, `search-backward-incremental` and `search-forward-incremental`, which move the cursor to the nearest match as you type. Stock tmux binds them only in the emacs table, to `C-r` and `C-s`, and the dotfiles bind neither.
			- This binding enters copy mode and opens an incremental search up in one step:
			- ~~~tmux
			  bind-key C-r { copy-mode; command-prompt -i -T search -p "(search up)" { send-keys -X search-backward-incremental -- "%%" } }
			  ~~~
			- After `Enter`, `n` and `N` work as they do after `?`.
		- TODO Add the incremental `prefix C-r` binding to `tmux.conf` in [[My/Repo/GitHub/codekiln/dotfiles]]
		- ### How this was checked
			- Each key ran on a separate tmux 3.8 server started with the dotfiles' `tmux.conf`, with a client attached and a pane holding 200 numbered lines, every 50th one marked `MARK`. `#{copy_cursor_line}` showed where the cursor landed.
				- `?MARK` from the bottom landed on line 200, then `n` went to 150 and 100, and `N` came back to 150 and 200.
				- `/MARK` from the top of the history went down to the first match, `n` went down to line 50, and `N` went back up.
				- Both `prefix C-r` bindings above opened the search up from the shell. With the incremental one, typing `line 1` and then `5` moved the cursor to line 199 and then to line 159 before `Enter`.
			- The command names and their directions come from the `tmux(1)` man page, under copy mode commands.
