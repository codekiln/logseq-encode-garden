logseq-entity:: [[Logseq/Entity/ChatGPT/Deep-Research/Report]]
cgpt-link:: https://chatgpt.com/c/6b29d05d-7754-83e9-b512-96b32fcc3b7c
date-created:: [[2026-12-21 Mon]]
see-also:: [[Markdown/Tool/Evaluation/Linters and Auto-Formatters for Table Alignment and Code Blocks]], [[rumdl]], [[My/Pref/Markdown]]

- # Markdown Table Alignment for Logseq, Obsidian, and Neovim Without Touching Anything Else
	- ## Summary
		- No existing tool, as of December 2026, aligns both ordinary Obsidian or GFM tables and Logseq's bullet tables while leaving every byte outside the table rows as it was.
		- [[rumdl]]'s MD060 rule comes closest. It rewrites only tables its parser recognizes, and it skips a whole table when padding could change a cell. It doesn't recognize a Logseq table, because the first row sits on a `- ` bullet and the other rows are tab-indented.
		- [[mdtf]] is the closest standalone tool: a small [[Go]] CLI that formats tables only. Its grammar requires every row to start with `|`, so it skips a Logseq table's first row.
		- The report ranks three paths: add a Logseq flavor to rumdl, test mdtf for Obsidian and CommonMark files, and build a small [[Rust]] tool if rumdl can't take the Logseq flavor.
		- Whole-document formatters ([[Prettier]], [[mdformat]], [[dprint]]), [[Obsidian/Plugin/Advanced-Tables]] and [[nvim/Plugin/vim-table-mode]] are ruled out for an unattended pre-commit path.
		- The evidence carries three labels. **Verified** means the project documents it, its source or API shows it, or a regression issue or test covers it. **Claimed** means the project advertises it and no test or independent reproduction was found. **Unverified** means too little was published to trust it without a test.
	- ## Bottom line
		- The closest existing fit is **rumdl MD060**. It has a table rule driven by a parser, an `aligned` style, `--check` and fix workflows, fast runs, a Rust binary, an Obsidian flavor, and a documented rule to leave a table alone when formatting a row could change a cell's content. MD060 works only on rows that rumdl's Markdown and table scanner already treat as a table, so the Logseq form, a `- | … |` header with tab-indented continuation rows, falls outside it.  [^1]
		- The most interesting new standalone tool is **[[mdtf]]**, a small Go CLI published in November 2026. It formats tables and leaves the rest of the document alone, reads stdin and writes stdout, keeps indentation, knows backtick and tilde fences and escaped pipes, measures CJK and emoji by display width, and can work on a range of lines. Its documented grammar requires each row to start and end with `|`, which leaves out a Logseq first row that starts with `- `. Its README also says it formats four-space-indented code blocks, so its parser is narrower than CommonMark on purpose.  [^2]
		- The ranked recommendation: prototype a Logseq flavor or table-block extension in rumdl first, test mdtf second for ordinary Obsidian and GFM tables, and write the small Rust tool if the rumdl change is awkward or upstream doesn't want Logseq semantics. Prettier, mdformat and dprint rewrite too much of a page. Advanced Tables has a documented history of reading pipes in code blocks as tables. vim-table-mode is an editor feature for interactive use, without a parser behind it.  [^3]
	- ## Candidate landscape
		- ### [[rumdl]] MD060
			- **Scope:** a table rule inside a linter and fixer; MD060 rewrites only tables the parser recognizes.
			- **Fence safety:** verified. MD060 rewrites only rows the Markdown parser recognizes. It skips malformed tables, indented code and raw HTML, and when formatting the pipes could change a cell's content it leaves the whole table as it was.  [^1]
			- **Logseq bullet tables:** not today. Recognition depends on the parser, and there is no Logseq flavor yet.  [^5]
			- **Neovim and pre-commit:** CLI, fix and check workflows, a Rust binary, a language server and editor integrations, and fast whole-repository scans.  [^3]
			- **Assessment:** the best tool to extend.
		- ### [[mdtf]]
			- **Scope:** a Go formatter that rewrites only the tables in a Markdown document.
			- **Fence safety:** claimed. The README says backtick and tilde fences stay as they are and escaped pipes are handled. That claim doesn't cover every malformed or nested fence.  [^2]
			- **Logseq bullet tables:** no. Every row must start and end with `|`, and `- | … |` fails that.  [^2]
			- **Neovim and pre-commit:** stdin and stdout, plus `-w` to write the file; a [[nvim/Plugin/conform.nvim]] formatter entry for it would be a few lines.  [^2]
			- **Assessment:** the best standalone tool to test.
		- ### [[mdtablefix]]
			- **Scope:** reflows tables by default; broader Markdown rewrites are opt-in.
			- **Fence safety:** claimed for fenced code and escaped pipes. It does far more than this job needs, and past bugs in its `--wrap` option changed a page's Markdown structure.  [^10]
			- **Logseq bullet tables:** unverified for a `- |` header.
			- **Neovim and pre-commit:** stdin, `--check`, `--diff`, in-place writes, choosing files from Git, and parallel processing.  [^11]
			- **Assessment:** worth a test, with more code to trust than mdtf or MD060.
		- ### [[fmt-md-tables]]
			- **Scope:** a [[Python]] CLI that formats tables only.
			- **Fence safety:** claimed. It says it skips backtick and `~~~` fences and handles `\|`; the codebase is tiny, and no tests for nested, list-indented or unclosed fences were found.  [^12]
			- **Logseq bullet tables:** unverified, and unlikely without code written for `- |`.
			- **Neovim and pre-commit:** stdin and stdout; Python's startup and dependencies suit save-time use less well.  [^12]
			- **Assessment:** a plausible fallback that is still young.
		- ### [[ftb]]
			- **Scope:** formats a table it is given; it doesn't scan a whole Markdown document safely.
			- **Fence safety:** none documented. The README describes table parsing, filling missing cells and irregular input. Feeding it a whole page goes beyond what it promises.  [^14]
			- **Logseq bullet tables:** no evidence.
			- **Neovim and pre-commit:** useful as a filter on a selection; it isn't safe to run on whole files automatically.
			- **Assessment:** not suitable unattended.
		- ### [[nvim/Plugin/vim-table-mode]]
			- **Scope:** creates and realigns tables interactively in Vim and Neovim.
			- **Fence safety:** it has explicit regular expressions for escaped separators, and it works on editor state and table rows, without a CommonMark parser.  [^15]
			- **Logseq bullet tables:** could be adapted for interactive use.
			- **Neovim and pre-commit:** good for editing by hand, with nothing for a repository or pre-commit.
			- **Assessment:** useful by hand; it can't be what keeps code blocks safe.
		- ### [[Obsidian/Plugin/Advanced-Tables]]
			- **Scope:** table navigation and formatting inside [[Obsidian]].
			- **Fence safety:** an issue that is still open shows it reading pipes inside triple-backtick code blocks as a table, and another long-standing issue reports misaligned emoji.  [^16]
			- **Logseq bullet tables:** doesn't apply to formatting Logseq pages in Neovim.
			- **Assessment:** don't use it as the formatter of record.
		- ### [[Logseq/Plugin/Markdown-Table-Editor]]
			- **Scope:** a table editor inside [[Logseq]]'s interface.
			- **Fence safety:** the marketplace listing and repository show table editing; nothing formats source files safely. Adjacent tables need a blank line between them.  [^17]
			- **Neovim and pre-commit:** none.
			- **Assessment:** no replacement for a CLI.
		- ### [[Marksman]]
			- A Markdown language server for navigation. Its documented code action creates and updates a table of contents, and its feature list has no table formatting.  [^18]
			- **Assessment:** out for this job.
		- ### [[Markdown/Oxide]]
			- A Markdown language server for personal knowledge management. Its Neovim setup exposes navigation and PKM features, and its earlier capabilities set `documentFormattingProvider = false`. No table formatter is documented.  [^19]
			- **Assessment:** a good companion language server, with no formatter.
		- ### [[nvim/Plugin/conform.nvim]]
			- A formatter runner for Neovim. By default it sends the whole buffer to a formatter's stdin, so it is only as safe as the formatter it runs.  [^20]
			- **Assessment:** the way to run whichever narrow CLI is chosen.
		- ### Others
			- The search also found older Go utilities such as [[mdtablefmt]] and `mdt`, npm packages such as `markdown-table-formatter`, and libraries that generate tables. They format one table or generated data; none scans a mixed Markdown document with a parser deciding what to leave alone, so none beats mdtf, rumdl or mdtablefix here.  [^21]
			- [[zero-md-formatter]] is new and builds in guards for unclosed fences, pipes in inline code and structural rollback, and refuses to write in its guarded mode when a check fails. It is a broader [[JavaScript]] formatter, and its claims are promising but young until its code and tests have more history.  [^22]
	- ## Where formatters go wrong
		- Find code blocks before finding tables, and treat an unclosed fence as running to the end of the file. That is how CommonMark and GFM define fenced blocks: backtick and tilde fences are real blocks, and their content is literal, so Markdown escapes don't apply inside them. The GFM spec shows that backslash escapes do nothing inside a fenced code block.  [^23]
		- A table detector that starts from "this line has several pipes" is unsafe without reliable fence tracking first. Advanced Tables shows the failure: it read pipes inside a triple-backtick code block as a table.  [^24]
		- Logseq raises the bar: a fence can open inside a bullet, so detection has to account for the bullet's prefix and can't look only for a line starting with three backticks or `~~~`. A robust tool either takes its block spans from a parser or implements the CommonMark fence rules itself: the fence character, the minimum run, a closing run at least as long, indentation and container prefix, and the end of the file. This follows from the CommonMark rules; no candidate is shown handling the Logseq nesting.  [^23]
		- Escaped pipes are the second boundary. GFM requires `\|` for a literal pipe in a table cell, including inside inline code, and micromark's GFM table code singles out `\|` inside inline code.  [^26] A cell splitter can't use `split('|')`: it has to scan with escapes in mind, and for GFM fidelity it also has to know inline code spans. mdtf, fmt-md-tables, rumdl, vim-table-mode and mdtablefix all claim or implement some handling of escaped pipes. Only MD060's documentation says what happens when formatting would change a cell's content: it skips the table.  [^2]
		- Obsidian aliases show the same problem. Obsidian's documentation says an alias pipe inside a table cell needs escaping, as in `[[Note\|Alias]]`. A bare `[[Page|alias]]` is ambiguous under the table grammar and has broken table rendering in the past.  [^28] A formatter should handle a bare alias pipe only as an explicit Obsidian or Logseq flavor option, and by default treat `\|` as data, an unescaped `|` as a cell boundary, and an ambiguous row as a reason to skip the table.
		- `((block refs))` and `key:: value` properties next to a table use no bare pipe, so a table-only formatter leaves them as they are unless they sit inside a table cell. What matters is that every byte outside the tables is copied through unchanged. Recent rumdl releases moved that way: they keep row prefixes during table repairs and keep table indentation inside JSX components, and its flavor system already has an Obsidian mode among several dialects.  [^5]
		- Unicode width is its own problem. mdtf says it measures display width for CJK and emoji.  [^2] Advanced Tables has an open emoji-alignment issue, and Obsidian users report CJK misalignment that comes partly from font metrics, so even a correct width calculation can't promise alignment in every font.  [^30] For Neovim in a terminal, a `unicode-width`-style calculation is the right baseline. ZWJ emoji, variation selectors, combining marks, ambiguous-width East Asian characters and font-specific glyphs can't be proven aligned everywhere, so a formatter should state its width model and test it.
		- The Logseq shape adds a parsing rule:
			- ~~~text
			  <TAB><TAB>- | Key | Mode | What it does |
			  <TAB><TAB>  | --- | --- | --- |
			  <TAB><TAB>  |... |... |... |
			  ~~~
		- A safe parser reads the first row's prefix as `<indent>- ` and each later row's prefix as the same indent plus two spaces, keeps those prefixes byte for byte, and rewrites only the table after them. This is close to rumdl's recent work on keeping row prefixes, but rumdl runs MD060 only after its scanner has decided a table exists.  [^31] So a Logseq flavor in rumdl is the better change: what's missing is recognizing the table, and the padding logic already works.
	- ## Speed at repository scale
		- rumdl published the only strong end-to-end benchmark among the serious candidates. In February 2026 it checked the 478 Markdown files of the Rust Book in a mean of **217 ms**, against 4.0 s for mdformat and 4.8 s for Prettier. The benchmark counts cold process start and a full repository check with rumdl's cache off, and notes that the tools do different amounts of work.  [^3]
		- That works out to about **0.45 ms per file** on that corpus. A straight line to 10,000 files gives about 4.5 s, but that is an estimate, and parallel runs, file system walks, file sizes, caching and the share of files with tables could move it a lot. Older stress data shows big speedups and scans of hundreds of files in under a second, which still isn't a 10,000-file table benchmark.  [^33]
		- mdtablefix processes several files in parallel with Rayon and can choose files from Git, and it publishes no milliseconds-per-file figure or 10,000-file time.  [^11] mdtf and fmt-md-tables publish no relevant benchmark. Their algorithms are simple enough that parsing and padding should take under a millisecond for a note-sized file, but that is an estimate. Go and Rust start fast enough to format on save; Python's start-up is more likely to dominate small files, though a persistent editor integration can hide it.
		- In Neovim, conform's default of sending the buffer to stdin and reading stdout suits mdtf or a custom Rust tool, with no temporary files.  [^20] Speed is easy to meet; correctness is the real constraint.
		- In pre-commit, pass only the staged Markdown files to a formatter with a stable `--check` contract, and leave a scan of all 10,000 files to CI. mdtablefix already has `--check`, `--diff` and Git file selection, and rumdl already has check and fix modes and whole-repository scans.  [^11]
	- ## Supply chain and operating risk
		- rumdl has the strongest distribution story. Its documentation says its GitHub release archives ship with SHA-256 checksums and **[[Sigstore]] build-provenance attestations**, and [[mise]]'s registry installs rumdl through the [[aqua]] backend with attestation checks.  [^35] GitHub artifact attestations are built on Sigstore, so they prove more than an unsigned binary with a checksum from the same release page.  [^36]
		- mdtablefix ships archives for Linux, macOS, Windows and FreeBSD with `.sha256` files and supports `cargo-binstall`; its documentation shows no Sigstore or GitHub provenance attestation.  [^11] A checksum next to an artifact catches corruption and supports pinning, and it doesn't prove where the build came from the way an attestation does.
		- fmt-md-tables is the reverse: it is Python, and PyPI shows Trusted Publishing and a GitHub Actions provenance attestation for both its wheel and its source distribution.  [^37] It is also very small. Its supply chain is better than an arbitrary PyPI package, though Python means carrying an interpreter and an environment, where the others ship one native binary.
		- mdtf is a tiny Go module with five commits and no GitHub releases; it installs with `go install …@latest`.  [^2] That is simple to read, with little maintenance history and no binary provenance yet. Pin a commit or module version in place of `@latest` for automated installs.
		- Obsidian and Logseq plugins run inside those apps and add JavaScript and plugin supply-chain surface. That may be fine for interactive editing, but they can't apply the same versioned change in Neovim, pre-commit and CI. Advanced Tables also calls itself experimental and warns that bugs may delete note data.  [^38]
		- For these priorities, the best shape is a small statically linked Rust or Go binary with pinned release provenance. rumdl already has that shape. A custom Rust CLI can ship through GitHub Releases, aqua or mise; getting into the aqua and mise registries is packaging work.
	- ## Build or extend
		- Extending rumdl makes more sense in December 2026 than a year earlier. rumdl now has Markdown flavors including Obsidian, rules that depend on the parser, a table-block scanner, kept table prefixes, table indentation fixes, and MD060's rule to skip a table it can't format safely.  [^5] It also already solves what a new tool would have to rebuild: configuration, finding files, ignore files, exit codes, speed, release artifacts, signatures and attestations, and an editor and language-server story.  [^35]
		- A plausible rumdl change adds a **`logseq` flavor** whose block scanner recognizes Logseq's bullet table and returns the table rows with prefixes that stay fixed. MD060 then reuses its width and rendering logic. This is an inference about the architecture, supported by recent changes that keep row prefixes and decide which parser owns a block.  [^31] The test of the change: no CommonMark behavior changes outside `flavor = "logseq"`.
		- Keep Logseq recognition narrow. A table needs a header that starts with `|`, a valid delimiter row with the exact continuation prefix, and later rows with that same prefix. A mismatch in prefix, delimiter count, closing pipe, escaped pipes or fence state skips the whole table. That is stricter than most formatters, and it accepts missing a table over rewriting something that wasn't one.
		- If rumdl can't take that without bending its parser model, a custom Rust tool is modest. The safe version is more than a regular expression and `split('|')`, but still small enough to own. It has about five parts: a lossless scanner over byte offsets, tracking of fence and container state, validation of table candidates, a cell tokenizer that knows escapes and inline code, and a renderer that replaces only validated table spans. The CLI adds stdin and stdout, `--check`, file arguments and an optional diff.
		- Don't make [[pulldown-cmark]]'s events the only source of truth for Logseq: the syntax needed isn't standard CommonMark, so it may never produce a `Table` event. rumdl uses pulldown-cmark for its CommonMark baseline, which is why its recognition boundary matters now.  [^5] A better design is a light lossless line scanner for containers and fences plus a strict table recognizer of your own, or a parser used only to find the spans to protect while you detect the Logseq form yourself.
		- [[Comrak]] is another possible parser, a CommonMark and GFM parser and formatter in Rust.  [^43] Rendering its AST back out is exactly what to avoid, because reserializing normalizes syntax outside the tables. With Comrak or [[markdown-rs]], use source positions to find protected and valid regions, then splice the original bytes.
		- Give the custom tool one strong invariant: **for any input, the output equals the input byte for byte outside the cell padding and the delimiter-row dashes of the tables it rewrites.** That says more than "renders the same", and a property test can check it by collecting the rewritten byte ranges and asserting every other range is identical.
		- The first version needs a regression fixture for each of these:
			- | Fixture                                         | Required result                                                       |
			  | ----------------------------------------------- | --------------------------------------------------------------------- |
			  | Backtick fence holding a perfectly formed table | Identical bytes                                                       |
			  | `~~~` fence holding pipes                       | Identical bytes                                                       |
			  | `- ~~~` under a tab-indented Logseq bullet      | Identical bytes through the matching close                            |
			  | Unclosed backtick or `~~~` fence                | Identical from the fence to the end of the file; nonzero in `--check` |
			  | Closing fence longer than the opener            | Recognized as CommonMark does                                         |
			  | The other fence character inside a fence        | Literal content                                                       |
			  | `\|` in a cell                                  | One cell, bytes kept                                                  |
			  | Inline code holding an escaped pipe             | No accidental split                                                   |
			  | `[[Page\|alias]]`, an escaped alias pipe        | One cell                                                              |
			  | A wikilink alias with a bare pipe               | Skip the table unless a Logseq or Obsidian option allows it           |
			  | Emoji, CJK or a combining sequence              | Column width from the documented display-width model                  |
			  | Malformed delimiter row or uneven cell counts   | Skip the whole table                                                  |
			  | `key:: value` properties next to a table        | Identical bytes                                                       |
			  | `((block-ref))`                                 | Identical bytes                                                       |
			  | CRLF, BOM, no final newline                     | Kept exactly                                                          |
		- Kept this strict, the tool is likely hundreds of lines, well short of thousands. The risk is in the parser boundary, for fences inside list items and pipes inside inline code, and the padding is easy. Treating anything ambiguous as "not a table" and leaving it alone keeps that risk down.
	- ## Ranked recommendation
		- **First: extend rumdl MD060 with a Logseq flavor and table recognizer.** Everything outside parsing is already solved: MD060 touches only tables, has alignment styles, works on Unicode width, has check and fix modes, runs fast on a whole repository, has flavor machinery that knows Obsidian, skips tables it can't format safely, ships a native Rust binary, and signs its releases with provenance. What's missing is narrow: recognize the Logseq table and keep its `- ` and continuation prefixes. Recent changes around prefixes and flavor-aware tables make this a realistic upstream contribution, with no fork of the formatter.  [^1]
		- **Second: test mdtf on Obsidian and CommonMark files.** It is the cleanest single-purpose CLI found: it changes only tables, reads stdin and writes stdout, keeps indentation, knows both fence styles and escaped pipes, measures Unicode by display width, and doesn't reflow the page. Its limit is easy to check: a row must start with `|`, so it won't see a Logseq first row. Test its fence handling against fences nested in lists and unclosed fences before formatting on save, because the README promises more than its published tests show.  [^2]
		- **Third, and probably where this ends if rumdl can't take the change: build the Rust tool.** When nothing outside validated table rows may change, a small tool built for this is justified. Its contract is narrower than a Markdown formatter's: find only provably valid tables, track fence and container state explicitly, splice only table spans, use Unicode display width, and refuse anything ambiguous. The byte-preservation invariant and skipping when unsure matter more than which parser library it uses.
		- Advanced Tables is out as the formatter of record because of its code-block false positive and unresolved emoji width.  [^16] vim-table-mode is out for automation because it is built for interactive editing and doesn't exclude code by syntax.  [^45] Prettier, mdformat and dprint are out because they format the whole document by design, and rumdl's benchmark shows the time that broader work costs.  [^3]
		- The line is clear: extend rumdl if its table scanner can accept a narrow Logseq flavor, and otherwise build. Wrapping a general formatter so it hides Logseq's bullet prefixes and puts them back afterward is a parser adapter in all but name, and it makes the safety invariant harder to reason about.
	- ## Footnotes
		- [^1]: https://github.com/rvben/rumdl/blob/main/docs/md060.md?utm_source=chatgpt.com
		- [^2]: https://github.com/timoreimann/mdtf
		- [^3]: https://rumdl.dev/benchmarks/?utm_source=chatgpt.com
		- [^5]: https://rumdl.dev/flavors/?utm_source=chatgpt.com
		- [^10]: https://github.com/leynos/mdtablefix
		- [^11]: https://github.com/leynos/mdtablefix?utm_source=chatgpt.com
		- [^12]: https://github.com/veeso/fmt-md-tables
		- [^14]: https://github.com/acamino/ftb?utm_source=chatgpt.com
		- [^15]: https://github.com/dhruvasagar/vim-table-mode/blob/master/plugin/table-mode.vim?utm_source=chatgpt.com
		- [^16]: https://github.com/tgrosinger/advanced-tables-obsidian/issues/44?utm_source=chatgpt.com
		- [^17]: https://logseq.github.io/marketplace/?utm_source=chatgpt.com
		- [^18]: https://github.com/artempyanykh/marksman/blob/main/docs/features.md?utm_source=chatgpt.com
		- [^19]: https://github.com/neovim/nvim-lspconfig/blob/master/lsp/markdown_oxide.lua?utm_source=chatgpt.com
		- [^20]: https://github.com/stevearc/conform.nvim/blob/master/README.md?utm_source=chatgpt.com
		- [^21]: https://pkg.go.dev/github.com/backplane/mdtablefmt?utm_source=chatgpt.com
		- [^22]: https://github.com/CodeSigils/zero-md-formatter?utm_source=chatgpt.com
		- [^23]: https://github.github.com/gfm/?utm_source=chatgpt.com
		- [^24]: https://github.com/tgrosinger/advanced-tables-obsidian/issues/130?utm_source=chatgpt.com
		- [^26]: https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-tables?utm_source=chatgpt.com
		- [^28]: https://github.com/obsidianmd/obsidian-skills/blob/main/plugins/obsidian/skills/obsidian-markdown/SKILL.md?utm_source=chatgpt.com
		- [^30]: https://forum.obsidian.md/t/monospace-font-with-korean-characters-or-unicode-characters-in-general-possibly/65682?utm_source=chatgpt.com
		- [^31]: https://docs.rs/crate/rumdl/latest/source/CHANGELOG.md?utm_source=chatgpt.com
		- [^33]: https://docs.rs/crate/rumdl/0.0.186/source/CHANGELOG.md?utm_source=chatgpt.com
		- [^35]: https://rumdl.dev/stability/?utm_source=chatgpt.com
		- [^36]: https://docs.github.com/en/actions/concepts/security/artifact-attestations?utm_source=chatgpt.com
		- [^37]: https://pypi.org/project/fmt-md-tables/?utm_source=chatgpt.com
		- [^38]: https://community.kepano.dev/plugins/table-editor-obsidian?utm_source=chatgpt.com
		- [^43]: https://crates.io/crates/comrak/?utm_source=chatgpt.com
		- [^45]: https://github.com/dhruvasagar/vim-table-mode?utm_source=chatgpt.com
