see-also:: [[Vimium]], [[Chrome/Q/What-is-the-best-way-to-control-Chrome-with-my-keyboard-and-do-vim-keybindings-work]]

- # Getting started with [[Vimium]]
	- Keys from the [philc/vimium README](https://github.com/philc/vimium), Vimium 2.4.2 from the Chrome Web Store, read [[2026-12-20 Sun]]. They work on any page except the Chrome Web Store and the New Tab page.
	- ## Turn it on
		- Your dotfiles install Vimium through `mise run omarchy:privileged`, which writes `/usr/share/google-chrome/extensions/dbepggeogbaibhgnhhndojpepiihcmeb.json`. Chrome reads that file only when it starts, and [[Omarchy]] keeps Chrome running after its last window closes.
		- If Vimium's icon isn't in Chrome's toolbar, restart Chrome with `systemctl --user restart omarchy-browser-prewarm.service`. Your open windows close; reopen them from Chrome's menu, History, "Recently closed".
		- Check that it took: open any web page and press `?`. Vimium's help appears.
	- ## The first keys to try
		- | Key | What it does |
		  |---|---|
		  | `?` | Show every Vimium key |
		  | `f` | Label every link; type a label to click it |
		  | `F` | The same, opening the link in a new tab |
		  | `j` / `k` | Scroll down / up |
		  | `d` / `u` | Scroll half a page down / up |
		  | `gg` / `G` | Jump to the top / bottom |
		  | `H` / `L` | Back / forward in history |
		  | `J` / `K` | Previous / next tab |
		  | `o` | Open a URL, bookmark or history entry in this tab |
		  | `O` | The same, in a new tab |
		  | `T` | Search your open tabs and jump to one |
		  | `yy` | Copy the page's URL |
		  | `/` then `n` / `N` | Find on the page, next / previous match |
		  | `x` / `X` | Close the tab / reopen the last closed tab |
		  | `i` | Insert mode: keys go to the page until [[Key/Escape]] |
	- ## When a site has its own keys
		- In a text field, Vimium stays out of the way: your keys type text. [[Key/Escape]] leaves the field.
		- On a site such as Gmail or GitHub, add an exclusion rule from Vimium's toolbar icon: turn Vimium off there, or list the keys to pass through to the site.
