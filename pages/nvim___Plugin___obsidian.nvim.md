logseq-entity:: [[Logseq/Entity/Software/Plugin]]
created-by:: [[Org/obsidian-nvim]]
see-also:: [[Obsidian]], [[Marksman]], [[Markdown/Oxide]]

- # [obsidian.nvim](https://github.com/obsidian-nvim/obsidian.nvim)
	- Works with [[Obsidian]] vaults from [[nvim]]: follows and completes wiki links, lists backlinks, renames notes with their links, and adds `:Obsidian` commands for daily notes, templates, tags, bookmarks and attachments. It runs its own language server inside Neovim and does not need the Obsidian app.
	- A community fork of [epwalsh/obsidian.nvim](https://github.com/epwalsh/obsidian.nvim), the original plugin, maintained by [[Org/obsidian-nvim]] since 2025. [[Person/neo451]] writes most commits.
	- By default it rewrites each note's frontmatter on save, adding `id`, `aliases` and `tags`. `frontmatter = { enabled = false }` turns that off.
	- [[LazyVim/Q/Which Obsidian plugin should I add to Neovim?]] compares it with Marksman and markdown-oxide.
