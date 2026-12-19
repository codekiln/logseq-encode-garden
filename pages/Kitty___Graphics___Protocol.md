logseq-entity:: [[Logseq/Entity/Standard]]
see-also:: [[tmux/Option/allow-passthrough]]

- # [Kitty graphics protocol](https://sw.kovidgoyal.net/kitty/graphics-protocol/)
	- A set of terminal escape sequences, defined by [[Kitty]], that send images to the terminal to draw in cells. [[Ghostty]] and [[WezTerm]] support it too, WezTerm only in part.
	- Its Unicode placeholders let a program put an image in text cells, so the image scrolls and clips with the text. [[nvim/Plugin/snacks.nvim]] uses them to draw images inline in Neovim.
	- Inside [[tmux]], the escape sequences reach the terminal only through [[tmux/Option/allow-passthrough]].
