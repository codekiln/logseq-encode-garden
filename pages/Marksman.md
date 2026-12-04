logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Person/Artem Pianykh]]
see-also:: [[LazyVim/plugins/extras/lang/markdown]], [[Markdown/Oxide]]

- # [Marksman](https://github.com/artempyanykh/marksman)
	- A [[Markdown]] language server written in F#. It follows, completes and renames ordinary links and wiki links, including `#heading` links, and lists backlinks. [[LazyVim/plugins/extras/lang/markdown]] runs it on every Markdown buffer; [[mise]] installs it in my dotfiles.
	- Resolves links across files only inside a project: a [[git]] repository or a folder holding `.marksman.toml`. It ignores links in YAML frontmatter.
	- [[LazyVim/Q/Which Obsidian plugin should I add to Neovim?]] compares it with obsidian.nvim and markdown-oxide.
