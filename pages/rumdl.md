logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Person/Ruben J. Jongejan]]

- # [rumdl](https://rumdl.dev)
	- [rvben/rumdl](https://github.com/rvben/rumdl) · [[GitHub/Star]]: 1,721 (checked 2026-12-04)
	- Markdown linter and formatter that reimplements the [[markdownlint]] rules and reads markdownlint config files.
	- Written in [[Rust]].
	- Flavors adjust the rules for Obsidian, MkDocs, MDX, Quarto, Pandoc and others, and a `[per-file-flavor]` table assigns them by glob. There is no Logseq flavor.
	- Installs through [[mise]] from its tool registry with `mise use -g rumdl`. A user config at `~/.config/rumdl/rumdl.toml` applies wherever a project has none.
	- [rvben/rumdl-pre-commit](https://github.com/rvben/rumdl-pre-commit) provides pre-commit hooks, and [rvben/obsidian-rumdl](https://github.com/rvben/obsidian-rumdl) runs it inside [[Obsidian]].
	- Answers [[Markdown/Q/Which two existing tools could lint Obsidian, Logseq and regular Markdown in a pre-commit hook an AI calls?]]
