logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[tmux/Option/status-keys]]

- # How can I paste into the search mode in the `Ctrl-b` switch-sessions pane in [[tmux]]?
	- ## [[AI Answer]]
		- **Short answer:** press `C-y`. It inserts the newest tmux paste buffer at the `(search)` prompt. `⌘V` in [[Ghostty]] does nothing there, because tmux throws a terminal paste away while a pane is in [[tmux/Mode/Tree]]. To search for text on the macOS clipboard, copy it into a tmux buffer first with `pbpaste | tmux load-buffer -`, then press `C-y`.
		- ### The keys that paste
			- The picker is [[tmux/Command/choose-tree]], opened by [[tmux/Prefix]] `s` or [[tmux/Prefix]] `w`. `/`, `?` and `C-s` all open its `(search)` prompt.
			- `C-y` pastes the newest tmux buffer. With `status-keys vi`, which the [[tmux/Config]] in the dotfiles sets, `C-y` works while you type; after `Escape`, `p` does the same.
			- The paste stops at the first newline, so a multi-line buffer gives only its first line.
			- `Enter` jumps to the match, and a second `Enter` switches to that session.
		- ### Why `⌘V` does nothing
			- [[Ghostty]] sends `⌘V` as a bracketed paste. tmux hands a bracketed paste to the pane, and when the pane is in a mode such as the session picker, tmux drops it.
			- The `:` [[tmux/Command/Prompt]] behaves differently. It is drawn on the status line, outside any pane, so `⌘V` works there.
		- ### Getting the macOS clipboard into a tmux buffer
			- From a shell, before opening the picker: `pbpaste | tmux load-buffer -`
			- From inside the picker, with a binding in the [[tmux/Config]] (`P` is unbound in stock tmux):
				- ~~~
				  bind-key P run-shell "pbpaste | tmux load-buffer -"
				  ~~~
				- Then, at the `(search)` prompt, press [[tmux/Prefix]] `P` and then `C-y`. Prefix keys still work while the search prompt is open.
		- ### Sources and tests
			- [[tmux/man]] for tmux 3.8, under `command-prompt`, lists *Insert top paste buffer* as `p` for vi and `C-y` for emacs.
			- tmux source at the `3.8` tag:
				- [mode-tree.c:1774](https://github.com/tmux/tmux/blob/3.8/mode-tree.c#L1774) opens the `(search)` prompt on `?`, `/` and `C-s`.
				- [prompt.c:1430](https://github.com/tmux/tmux/blob/3.8/prompt.c#L1430) pastes on `C-y`, and [prompt.c:894](https://github.com/tmux/tmux/blob/3.8/prompt.c#L894) turns vi `p` into `C-y`. [prompt.c:962](https://github.com/tmux/tmux/blob/3.8/prompt.c#L962) stops the paste at a control character such as a newline.
				- [server-client.c:1504](https://github.com/tmux/tmux/blob/3.8/server-client.c#L1504) sends a bracketed paste to the pane, and [window.c:2056](https://github.com/tmux/tmux/blob/3.8/window.c#L2056) discards it when the pane is in a mode.
			- Tested on 2026-12-08 in a scratch tmux 3.8 server with `status-keys vi`, driven through a second scratch server as its terminal:
				- `C-y`, and `Escape` then `p`, inserted the buffer at `(search)`.
				- A bracketed paste left `(search)` empty, while the same bracketed paste at the `:` prompt arrived.
				- The `P` binding above, pressed with the search prompt open, loaded a buffer that `C-y` then pasted.
			- The `⌘V` result for [[Ghostty]] is inferred from the bracketed-paste test. A real Ghostty window was not tested.
