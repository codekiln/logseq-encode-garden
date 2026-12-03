logseq-entity:: [[Logseq/Entity/Software/Plugin]]

- # [blink.cmp](https://github.com/saghen/blink.cmp)
	- A completion plugin for [[nvim]]. [[LazyVim]] installs it as its completion menu, with the sources `lsp`, `path`, `snippets` and `buffer`.
	- Each source is a provider under `sources.providers`. A provider's `enabled` option takes a function, so a source can be off in one buffer and on in the next.
	- The Path source completes file names after `/`, relative to the buffer's folder. In a Logseq garden it lists the files in `assets/` beside the ones that `lsg lsp` from [[Person/codekiln/GitHub/logseq-gardener]] offers from v0.0.63, so codekiln's Neovim config turns the Path source off in a buffer whose server completes asset files.
	- Docs: [Sources](https://cmp.saghen.dev/configuration/sources)
