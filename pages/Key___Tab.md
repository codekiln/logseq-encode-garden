logseq-entity:: [[Logseq/Entity/Key]]
alias:: [[⇥]]
- # Tab (⇥)
	- Key that inserts a tab character or moves focus to the next field; with [[⇧]] held it moves back, and in an outliner such as [[Logseq]] it indents the current block and [[⇧]] + [[⇥]] outdents it.
	- ## Larger Context
		- A terminal sends Tab as the same byte as `CTRL-I`, so Neovim reads both as one key unless the terminal speaks the CSI u or modifyOtherKeys protocol (`:h tui-input`, `:h CTRL-I`). In normal mode that key jumps forward in the jumplist.
