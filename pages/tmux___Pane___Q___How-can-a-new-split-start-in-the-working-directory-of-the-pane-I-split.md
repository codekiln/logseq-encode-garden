logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[tmux/Pane/Q/What's the easiest way to get the CWD of a pane?]], [[tmux/Pane/Q/Is-there-a-way-to-minimize-a-pane]], [[My/Principle/Simplify/Prefer Standards and Defaults]]

- # How can a new split start in the working directory of the [[tmux/Pane]] I split?
	- Asked 2026-12-10. In my words:
		- "But tmux, when I open up a new shell, it doesn't seem to respect the working directory ... I think ideally, if I split a pane, then the shell that opens up in the next pane should have the same working directory as the pane I split. Can you add a question about whether that is easy or possible, or what, according to my principles, is the easiest way to achieve that behavior?"
	- ## [[AI Answer]]
		- Written by Claude Opus 5.5 (`claude-opus-5-5`) in [[Claude Code]], 2026-12-10, against tmux 3.8 and the dotfiles at [`13c6358`](https://github.com/codekiln/dotfiles/tree/13c6358c51b01a4d98275b6faeaed0fc909548fd).
		- **Short answer:** it's easy, and you can have it today with no config. In the pane you want to split, type `tmux splitw -h` for a side-by-side split, the same split as `<prefix> %`, or `tmux splitw` for top and bottom, the same as `<prefix> "`. The new pane opens in that shell's directory.
		- ## Why the stock keys don't do it
			- `<prefix> "` and `<prefix> %` run a bare `split-window`, as `tmux list-keys -T prefix` shows. A pane split from a key starts in the session's working directory, `#{session_path}`, which is the directory the session started in, not the one you `cd`'d to.
			- `tmux splitw` typed in a shell is a tmux command run from that shell, and tmux starts the new pane in that shell's directory. I checked this on 2026-12-10 on a throwaway tmux 3.8 server: `tmux splitw` run from a shell opened its pane in that shell's directory, not in the session's.
		- ## Making the keys do it
			- Two lines in `chezmoi/dot_config/tmux/tmux.conf` of the dotfiles keep your keys and change only where the new shell starts. `#{pane_current_path}` is the directory of the pane you're in when you press the key:
				- ~~~
				  # A split from a stock key opens in the session's start directory, so the new shell has to
				  # cd back to where the split pane already was. `-c "#{pane_current_path}"` starts it there.
				  # The keys keep their stock splits, so nothing new needs learning.
				  # logseq://graph/logseq-encode-garden?page=tmux/Pane/Q/How-can-a-new-split-start-in-the-working-directory-of-the-pane-I-split
				  bind-key '"' split-window -c "#{pane_current_path}"
				  bind-key % split-window -h -c "#{pane_current_path}"
				  ~~~
			- I checked the flag on the same throwaway server: from the pane in `/usr/share`, `split-window -h -c "#{pane_current_path}"` opened its pane in `/usr/share`.
			- The dotfiles' tmux spec rules this out today. [`openspec/specs/chezmoi-managed-tmux/spec.md`, "stock keys keep their stock bindings"](https://github.com/codekiln/dotfiles/blob/13c6358c51b01a4d98275b6faeaed0fc909548fd/openspec/specs/chezmoi-managed-tmux/spec.md#L53-L57) says the config "does not rebind any key that a stock tmux prefix table already binds", and `"` and `%` are stock keys. So the change starts as a dotfiles issue and an OpenSpec change that allows these two rebinds, then the two lines.
			- The spec allows binding a key tmux leaves unbound, such as `|` and `_`. That keeps the spec as it is, but you'd learn two new keys, and `"` and `%` would still open in the session's directory.
		- ## What I recommend
			- Type `tmux splitw -h` for now. It costs nothing and shows whether you split often enough to want a key for it.
			- If you do, rebind `"` and `%` through the OpenSpec change. Your config's first line says it stays close to default tmux behavior, and [[My/Principle/Simplify/Prefer Standards and Defaults]] asks that a customization come from a must. Wanting the new shell where you already are is a must you've stated, and the rebind meets it without a single new key to learn. Binding `|` and `_` would add two keys and leave the ones you already use behaving as they do now.
		- ## Sources
			- [tmux(1)](https://man.openbsd.org/tmux.1): `split-window` and its `-c start-directory`; FORMATS, `pane_current_path` and `session_path`.
