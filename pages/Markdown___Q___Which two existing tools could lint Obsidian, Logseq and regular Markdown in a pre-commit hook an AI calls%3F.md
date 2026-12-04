logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Markdown/Tool/Evaluation/Linters and Auto-Formatters for Table Alignment and Code Blocks]], [[lefthook]]

- # What are the top two existing tools I could put into my [[My/Dotfiles]] to create a pre-commit [[git/hook]] that lints [[Obsidian]] Markdown, [[Logseq]] Markdown and regular [[Markdown]], which an AI could call inside a git hook to make sure it didn't break formatting?
	- ## [[AI Answer]]
		- **Short answer:** [[rumdl]] for the fast syntax check, and [[hyalo-cli]] for checking that Obsidian wikilinks resolve. Neither one catches the `<Course Name>` placeholder, and neither understands Logseq's outline format, so the placeholder and Logseq block references both need a small script of your own.
		- rumdl 0.3.10 was run on test pages on [[2026-12-04 Fri]]. The hyalo-cli claims come from its README and are untested.
		- ## [[rumdl]]: the fast syntax check
			- Source: [rvben/rumdl](https://github.com/rvben/rumdl). Docs: [rumdl.dev](https://rumdl.dev) and the [README on docs.rs](https://docs.rs/crate/rumdl/0.2.4/source/README.md).
			- A [[Rust]] reimplementation of [[markdownlint]]. It implements all 53 markdownlint rules under the same IDs, reads existing `.markdownlint.*` config files, and adds rules of its own. Exit code 1 means violations and exit code 2 means the tool failed.
			- **Speed:** its [comparison page](https://docs.rs/crate/rumdl/0.2.4/source/docs/markdownlint-comparison.md) claims 10 to 30 times faster than markdownlint on a single file. A handful of staged files should finish well under a second, and the tool never makes network requests.
			- **Obsidian:** it ships an [`obsidian` flavor](https://docs.rs/crate/rumdl/0.2.4/source/docs/flavors/obsidian.md) that accepts `#tags`, callouts, `%%comments%%`, `==highlights==`, Dataview fields and Templater `<% %>` tags. The docs list wikilinks and block references as compatible but describe no rule that parses them. It does not check that a wikilink's target exists.
			- **Logseq:** there is no Logseq flavor. Tab-indented `- ` blocks will trip the hard-tab rule (MD010) and the list-indent rules, and `key:: value` lines and `((block refs))` read as plain text. A Logseq config would turn those rules off and keep the HTML and code-block rules.
			- **The `<Course Name>` case:** missed. Under CommonMark, `<Course Name>` is a well-formed opening tag named `Course` with an attribute `Name`, which is why Obsidian swallowed the rest of the page. rumdl's MD033 reports only known HTML element names: on a test page it reported `<div>` and passed both `<Course Name>` and `<course>`, with or without the `obsidian` flavor.
			- **Links:** MD057 checks that relative Markdown links point at files that exist, and MD051 checks `#fragment` anchors, across files when given a directory.
			- **Pre-commit:** [rvben/rumdl-pre-commit](https://github.com/rvben/rumdl-pre-commit) provides the hook ids `rumdl` and `rumdl-fmt`. From [[lefthook]], `rumdl check {staged_files}` works directly. A `[per-file-flavor]` table maps globs to flavors, so one config can treat a vault's pages as `obsidian` and a README as `standard`.
			- **Speed on a garden:** 40 pages of this garden took well under a second. With the garden's `.markdownlint.yaml`, which rumdl reads, the remaining noise was MD005 on most outlines and MD031 next to fenced code blocks inside bullets. `rumdl fmt` would fix MD031 by adding blank lines, which Logseq pages do not allow.
			- **Layer:** the fast syntax check. Its docs describe no check for unclosed code fences or malformed YAML frontmatter.
		- ## [[hyalo-cli]]: checking that wikilinks resolve
			- Source and docs: [hyalo-cli on crates.io](https://crates.io/crates/hyalo-cli) and its [README on docs.rs](https://docs.rs/crate/hyalo-cli/0.7.3/source/README.md).
			- A [[Rust]] command-line tool for Obsidian-style vaults. `hyalo find --broken-links` lists files with unresolved wikilinks or Markdown links. `--file` can be repeated to name the staged files, and backlinks are built from every `.md` file in the vault.
			- **Speed:** the README claims vaults of more than 10,000 files in under a second.
			- **Obsidian:** it resolves a target the way Obsidian does: case-insensitive exact match, then the name with or without `.md`, then a unique file name anywhere in the vault. The README does not say whether it checks `[[Page#Heading]]` anchors, `#^block` ids, aliases, or `![[image.png]]` embeds.
			- **Logseq:** nothing. Its tag and property model is YAML frontmatter.
			- **The `<Course Name>` case:** no. It looks at links only.
			- **Pre-commit:** run it from [[lefthook]] with the staged files passed as `--file` arguments. The README does not state its exit codes, so check that a broken link exits non-zero before relying on it in a hook.
			- **Layer:** the link check, for Obsidian vaults.
		- ## What neither tool covers
			- **Logseq block references.** In Logseq every `[[Page]]` resolves, because a link alone makes the page exist. The links that can actually break are `((uuid))` block references and links to files under `assets/`. A short script can collect each `((uuid))` in the staged files and look for a matching `id:: uuid` line anywhere under `pages/` and `journals/`. [[Person/codekiln/GitHub/logseq-gardener]] already resolves block references when it publishes a garden, so it would be a natural home for this check.
			- **Angle-bracket placeholders.** A word in angle brackets that is not an HTML element name, such as `<Course Name>`, passes rumdl. A pattern check for `<` followed by a capital letter or a space, outside code, would catch it.
			- **Logseq properties.** No tool found checks `key:: value` syntax.
			- **Unclosed code fences and malformed frontmatter.** CommonMark lets an unclosed fence run to the end of the file without error, and neither tool documents a check for it or for invalid YAML.
		- ## Runners up
			- [[markdownlint]] through [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2): the same rules as rumdl, including MD033, but it runs on [[NodeJS]], starts slower, and has no Obsidian mode.
			- [mdlint-obsidian](https://github.com/codeafix/mdlint-obsidian): its rules cover unclosed wikilinks and embeds, invalid or unclosed frontmatter, unclosed code blocks, raw HTML and broken links, which is most of both layers for Obsidian. It lost because it has one star and one maintainer, and its command takes a single file or a directory. It is the one worth a trial to fill the fence and frontmatter gap.
			- [llmwiki-tooling](https://docs.rs/crate/llmwiki-tooling/0.1.1/source/README.md): `links broken` checks pages, headings and blocks, but it is at version 0.1.1 and does not document taking a list of files.
			- [obsidian-cli-inspector](https://docs.rs/crate/obsidian-cli-inspector/0.0.4/source/README.md): its README lists wikilink parsing as a future phase.
			- [[Markdown/Oxide]] and [markymark](https://sethyanow.github.io/markymark/usage/diagnostics): both report broken wikilinks, but as language servers inside an editor. markymark's single-file mode cannot verify links across files.
			- [[lychee]]: checks URLs and file links, and does not parse wikilinks.
			- [[Vale]]: checks prose, and the dotfiles already run it for the words-to-avoid list.
			- [[dprint]], [[mdformat]] and [[Prettier]]: formatters. A formatter that does not know Logseq's outline would reflow its blocks.
		- ## Sketch of the hook in the dotfiles
			- This is a suggestion and has not been tried.
			- Install `rumdl` and `hyalo-cli` through [[mise]] in `chezmoi/dot_config/mise/config.toml`, next to `lefthook` and `vale`.
			- Add a global mise task, `markdown:lint`, beside `secrets:scan`. It takes file paths, finds the garden root for each, and picks a config by what it finds:
				- a parent with `logseq/config.edn`: rumdl with a Logseq config, then the block-reference script;
				- a parent with `.obsidian/`: rumdl with the `obsidian` flavor, then `hyalo find --broken-links` on those files;
				- anything else: rumdl with the `standard` flavor.
			- Each garden's `lefthook.yml` calls it the way the Logseq gardens already call `logseq:fix-wikilink-labels`:
				- ~~~yaml
				  pre-commit:
				    commands:
				      markdown-lint:
				        glob: "*.md"
				        run: mise run markdown:lint {staged_files}
				  ~~~
			- An AI can run the same command on the files it changed, `mise run markdown:lint <files>`, before it commits.
