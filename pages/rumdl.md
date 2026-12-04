logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Person/Ruben J. Jongejan]]

- # [rumdl](https://rumdl.dev)
	- [rvben/rumdl](https://github.com/rvben/rumdl) · [[GitHub/Star]]: 1,721 (checked 2026-12-04)
	- Markdown linter and formatter that reimplements the [[markdownlint]] rules and reads markdownlint config files.
	- Written in [[Rust]].
	- Flavors adjust the rules for Obsidian, MkDocs, MDX, Quarto, Pandoc and others, and a `[per-file-flavor]` table assigns them by glob. There is no Logseq flavor.
	- Installs through [[mise]] from its tool registry. A user config at `~/.config/rumdl/rumdl.toml` applies wherever a project has none.
	- [rvben/rumdl-pre-commit](https://github.com/rvben/rumdl-pre-commit) provides pre-commit hooks, and [rvben/obsidian-rumdl](https://github.com/rvben/obsidian-rumdl) runs it inside [[Obsidian]].
	- MD033 reports only known HTML element names, so a placeholder like `<Course Name>` passes (tested with 0.3.10 on 2026-12-04).
	- The registry's aqua backend failed GitHub attestation verification for 0.3.10 on 2026-12-04; `mise use -g github:rvben/rumdl` installed it.
	- Answers [[Markdown/Q/Which two existing tools could lint Obsidian, Logseq and regular Markdown in a pre-commit hook an AI calls?]]
