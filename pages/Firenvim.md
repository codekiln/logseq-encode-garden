logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Person/Ghjuvan-Lacambre]]
date-created:: [[2019-03-08 Fri]]

- # [Firenvim](https://github.com/glacambre/firenvim)
	- [[GitHub/Star]] count: 6,181 (checked [[2026-12-19 Sat]])
	- [Chrome Web Store listing](https://chromewebstore.google.com/detail/firenvim/egpjdkipkomnmjhjmdamaniclmdlobbo). Also on Firefox Add-ons.
	- Turns the browser into a [[Neovim]] client: a textarea becomes an embedded Neovim with the user's own config, `:w` writes the text back and `:q` returns to the textarea.
	- Two parts: a Neovim plugin, installed with [[lazy.nvim]] as `{ 'glacambre/firenvim', build = ":call firenvim#install(0)" }`, and a [[Chrome/Extension]] that starts Neovim through native messaging.
	- Takes over every textarea by default. With takeover set to never, [[⌃]] + [[Key/E]] calls it on demand; the key is set at `chrome://extensions/shortcuts`.
	- Sets `g:started_by_firenvim`, so an init.lua can load a lighter config inside the browser.
	- Written in [[TypeScript]]. GPL-3.0 license.
	- Recommended for vim editing in text fields on [[Chrome/Q/What-is-the-best-way-to-control-Chrome-with-my-keyboard-and-do-vim-keybindings-work]].
