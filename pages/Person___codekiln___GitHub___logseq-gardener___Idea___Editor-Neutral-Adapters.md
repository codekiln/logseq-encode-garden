see-also:: [[Person/codekiln/GitHub/logseq-gardener]], [[Person/codekiln/GitHub/logseq-gardener/Idea/Rust-Desktop-App-with-Neovim-at-a-Block]], [[Emacs]], [[Neovim]]

- # Editor-Neutral Adapters
	- ## [[My Notes]] [[2026-12-16 Wed]]
		- People who want to use another editor have reusable tools to make it their own.
		- I don't use [[Emacs]], but I don't want a design that stops an Emacs user from writing an adapter so the split holds Emacs instead of [[LazyVim]].
		- I really care about architecture the way that's general purpose.
	- ## [[AI/Response]]
		- The language server is the part that is already editor-neutral. `lsg lsp` speaks the [Language Server Protocol](https://microsoft.github.io/language-server-protocol/), so any editor with an LSP client can reach the garden's links, tags and block references ([lsg/How To/Edit a Logseq Graph in Neovim](https://github.com/codekiln/logseq-gardener/blob/main/logseq-gardener-docs/pages/lsg___How%20To___Edit%20a%20Logseq%20Graph%20in%20Neovim.md)). Emacs ships such a client, Eglot ([Eglot manual](https://www.gnu.org/software/emacs/manual/html_mono/eglot.html)).
		- The split in [[Person/codekiln/GitHub/logseq-gardener/Idea/Rust-Desktop-App-with-Neovim-at-a-Block]] is the part that would need an adapter per editor. Neovim's UI protocol is Neovim's own, so an Emacs adapter would need another way to show Emacs in the split and to tell the app which block it is editing.
