see-also:: [[My/Principle/Simplify/Minimize Surface Area]], [[My/Principle/Simplify/Create Uniform Interfaces]], [[My/Principle/Simplify/Prefer Standards and Defaults]]

- prefer modular solutions: a part with one owner, a clear boundary and a documented interface, such as a plugin its host loads, over code copied into someone else's config.
- a module carries its own defaults and options. adopting it takes a few lines, and changing it means setting an option, not editing copied code.
- modules stay out of each other's settings, so adding one can't silently break another.
- # [[Examples]]
	- ### A [[lazy.nvim]] plugin instead of pasted Lua
		- a tool that adds Neovim features ships them as a plugin, and a [[LazyVim]] user adds it with a short plugin spec, like any other plugin.
		- [[Person/codekiln/GitHub/logseq-gardener]] had readers paste its setup into their own config instead. Its startup code shared nvim-lspconfig's `init` with other config, and one replaced the other.
