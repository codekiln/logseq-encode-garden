growth-stage:: Seedling
planted:: [[2026-12-18 Fri]]
see-also:: [[LazyVim/Q/How-can-I-turn-off-the-spell-checker-in-Markdown-files-and-default-to-having-it-off]], [[My/Principle/Simplify/Avoid Cognitive Load]], [[My/Principle/Simplify/Prefer Standards and Defaults]]

- **Seedling, tentative.** An idea I have just started, rough and unrefined, in the sense of the growth stages on [[Person/Maggie Appleton/Garden]] ([[Design/Report/26/12/Design-Survey-of-maggieappleton-com]] quotes her definitions). This is a preference I lean toward, not a rule. I hold it with low confidence, from one example, and expect it to change as I use it.
- # A text editor starts with minimal formatting and adds features as opt-in layers
	- An editor opens a file showing the text and little else. Each feature that marks up, rewrites or comments on the text is a layer I turn on when I want it, for a window, a file type or a session.
	- A layer earns a place in the default only when it is right often enough that its marks mean something. A feature that flags too much trains me to ignore it, and then it is noise on every screen.
	- The context is [[LazyVim]] on [[nvim]]. LazyVim puts most of its features behind toggles under `<leader>u`, so a layer is usually one key away.
- # Examples
	- ## Spell checking, the first one
		- I would like spell checking if it worked intelligently, but it flags way, way too many false positives to be useful to me. Basically every technology is a spelling mistake.
		- So my [[nvim]] starts with spelling off, and `<leader>us` turns it on for a window when I want it. [codekiln/dotfiles#576 · start Neovim with spell checking off](https://github.com/codekiln/dotfiles/pull/576) made that change; [[LazyVim/Q/How-can-I-turn-off-the-spell-checker-in-Markdown-files-and-default-to-having-it-off]] explains where LazyVim turns it on.
		- Spell checking would earn its way back into the default if it knew technical vocabulary well enough that a flagged word was usually a typo.
