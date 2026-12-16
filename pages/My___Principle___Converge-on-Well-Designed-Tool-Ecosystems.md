see-also:: [[My/Principle/Simplify/Prefer Standards and Defaults]], [[My/Principle/Prefer-Modular-Solutions]], [[LV4AD]], [[Omarchy]]

- someone whose preferences match mine should have a seamless experience with what I build and share.
- my dotfiles converge on widely adopted tools that I use deeply, with sensible defaults and minimal customizations.
- I follow tools whose communities have a high sense of design, and I work inside the ecosystem such a tool is built for, so its parts tie together.
- # In my words
	- [[My Note]] [[2026-12-16 Wed]]
		- What I want is for someone whose preferences match mine to have a seamless experience. And I want my dotfiles to converge on widely adopted tools I use deeply with sensible defaults and minimal customizations. And I want to follow tools that have community around them that has a high sense of design. LazyVim, as explained in the book LazyVim for Ambitious Developers, is meant to work within an ecosystem where everything ties together.
- # [[Examples]]
	- ### [[LazyVim]]
		- [[LV4AD]] treats LazyVim as a set of plugins and keys designed to work together. Its author writes that he has "only one autocmd because LazyVim does such a good job of configuring filetype-specific behaviours", in [Chapter 19](https://lazyvim-ambitious-devs.phillips.codes/course/chapter-19/).
		- a plugin I add fits that ecosystem: its keys clash with nothing in LazyVim or LazyVim's extras.
	- ### [[Person/codekiln/GitHub/logseq-gardener]]
		- its Neovim plugin ships my setup as defaults, so another LazyVim user who keeps Logseq gardens gets the same setup from one install spec, and my dotfiles keep only the install spec.
- # [[Why]]
	- a setup that stays close to a well-designed tool's defaults works for anyone who knows the tool, and the tool's own documentation explains it.
	- a design-minded community keeps improving those defaults, so following them brings improvements I didn't have to make.
	- each customization I add makes my setup harder to share and drifts from the ecosystem as the tool changes.
