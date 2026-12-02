tags:: [[AI/Prompt]]
see-also:: [[Person/codekiln/GitHub/logseq-gardener/Project/Brief]], [[nvim/LSP/foldingRange]]

- # Neovim Compatibility Loop
	- A repeating agent task: improve how well codekiln's Neovim handles Logseq gardens, one focused change per iteration, through 2026-12-06. Most of the work lands in `lsg lsp` in [codekiln/logseq-gardener](https://github.com/codekiln/logseq-gardener); the Neovim side is `chezmoi/dot_config/nvim/lua/plugins/logseq-gardener.lua` in [codekiln/dotfiles](https://github.com/codekiln/dotfiles).
	- ## Prompt to start it
		- Run this in Claude Code from a logseq-gardener worktree, with the dotfiles and this garden added as working folders:
		- ```
		  /loop Work on the logseq-gardener project to improve Logseq compatibility in the custom neovim plugin installed in codekiln's dotfiles. Each iteration: find the next most valuable compatibility gap (Logseq-flavored markdown behaviors such as blocks, properties, wikilinks, tags, journals, block refs, embeds, queries, namespaces), implement and test a focused improvement in the dotfiles and/or logseq-gardener worktrees, and open/merge a PR per repo following repo conventions. Keep a running log of what was done and what's next. Stop after Sunday 2026-12-06. Start by reading the page Person/codekiln/GitHub/logseq-gardener/Project/Neovim Compatibility Loop in logseq-encode-garden and continue from its Next section.
		  ```
	- ## Next
		- Finish what is open, in this order:
			- Merge [PR #675 — sync and archive lsp-outline-navigation](https://github.com/codekiln/logseq-gardener/pull/675) when `build-plugins` passes. It closes cleanup [Issue #673](https://github.com/codekiln/logseq-gardener/issues/673).
			- Merge [PR #677 — write a block id when completion references a block without one](https://github.com/codekiln/logseq-gardener/pull/677) when CI passes. It closes [Issue #676](https://github.com/codekiln/logseq-gardener/issues/676).
			- release-plz then opens a release PR, and its bot merges it; check that the release published.
			- Run cleanup [Issue #678 — Sync and archive lsp-mint-block-ids](https://github.com/codekiln/logseq-gardener/issues/678).
			- On or after 2026-12-03, run `mise up github:codekiln/logseq-gardener`, open a garden page with a `collapsed:: true` block in Neovim, and check that it folds by block and opens that block closed.
		- Then pick the next gap. Candidates, most useful first:
			- A heading line with no bullet should start a block in the fold and symbol tree, as Logseq treats it. `index::block_tree` in the SDK builds only from bullets today.
			- Journal helpers from [Issue #638](https://github.com/codekiln/logseq-gardener/issues/638): complete `today`, `tomorrow` and `yesterday` after `[[` to the configured journal title, and a way to open today's journal.
			- Inlay hints that show a referenced block's text after each `((uuid))`.
			- Code actions: create the file for a page link, extract a block and its children to a new page, copy a reference to the cursor's block (writes `id::` if missing, reusing `index::id_line_edit`).
			- More diagnostics: missing asset files.
			- Merge two pages when a rename targets an existing page, as Logseq's `merge-pages!` does.
	- ## How each iteration goes
		- **logseq-gardener**
			- File a GitHub issue and make it a sub-issue of [Issue #638](https://github.com/codekiln/logseq-gardener/issues/638): `gh api -X POST repos/codekiln/logseq-gardener/issues/638/sub_issues -F sub_issue_id=<issue id, not number>`. Branch `codekiln/<issue>-<slug>` from `origin/main`.
			- Write an OpenSpec change with the skills in `.rulesync/skills/`, following [[My/Pref/Dev/AI/OpenSpec]]: `Resolved Questions` and `Open Questions` in `design.md`, citations as GitHub links. `openspec validate <change> --strict` must pass.
			- Keep queries in the SDK (`crates/logseq-gardener-sdk/src/index/`) and protocol code in `crates/logseq-gardener-lsp`. End-to-end tests go in `tests/lsp_*.rs` against `tests/fixtures/lsp-garden`.
			- Run `cargo test --workspace`, `cargo clippy --all-targets -- -D warnings`, `mise run lsp:nvim-check` and `mise run docs:check`. Update `lsg/How To/Edit a Garden in Neovim`, `lsg/Ref/Command Line` and the `lsg lsp` help text in `src/help.rs`.
			- Measure on this garden with a release build. The epic's target is 100 ms at the 95th percentile. `scripts/lsp/perf.py` has a `Server` class and `measure_loads` that a short script can reuse for one request type.
			- Open the PR, then file a cleanup sub-issue under the implementation issue, as [Issue #678](https://github.com/codekiln/logseq-gardener/issues/678) does. Merge when CI passes; the session may merge its own PRs in this repo.
			- After merge, follow `lsg/How To/Finish an OpenSpec Change After Merge` from a fresh worktree under `.worktrees/`: sync each delta into `openspec/specs/`, `openspec archive <change> --skip-specs -y`, `mise run openspec:validate`, `mise run ci`, and a separate PR. If `main` moved, merge it into the cleanup branch before merging.
		- **dotfiles**
			- Every change gets a GitHub issue, a branch `codekiln/<issue>-<slug>`, an OpenSpec change with `## Citations` as `logseq://` links in `proposal.md` and `design.md`, and a PR. The repo has no CI; hooks must pass, and the session merges.
			- A technology in a config comment links its entity page here, such as [[nvim/LSP/foldingRange]]; create the page when it is missing.
			- After merge: pull the root checkout, `chezmoi diff` the one target, `chezmoi apply` that target, then archive the change in a follow-up PR.
	- ## Things that cost time
		- mise's `minimum_release_age` holds a new `lsg` release back for a day. Leave the setting alone; test with `target/release/lsg` instead.
		- `lua/config/lazy.lua` puts the mise shims first in `PATH`, so `PATH=… nvim` still runs the installed `lsg`. Set `vim.env.PATH` with `-c` after startup and open the page with `-c "edit …"` afterwards.
		- LazyVim switches to LSP folds only when no other plugin set `foldexpr`, and Markdown buffers already have the Tree-sitter one; the dotfiles set it for garden buffers.
		- `vim.lsp.foldclose()` closes nothing until Neovim has evaluated `vim.lsp.foldexpr()` once; call it after the first `textDocument/foldingRange` response, from an `LspRequest` autocommand.
		- Two SDK tests that share one temporary folder race in CI. Give each test its own folder with a counter.
		- The git stash list is shared with other sessions. Use a work-in-progress commit instead of `git stash`.
	- ## Log
		- 2026-12-02 (Claude Opus 5.5)
			- [PR #672](https://github.com/codekiln/logseq-gardener/pull/672), released in v0.0.55: folding ranges with collapsed blocks as `region`, document symbols and workspace symbols. Cleanup [PR #675](https://github.com/codekiln/logseq-gardener/pull/675) waits on CI.
			- [codekiln/dotfiles PR #244](https://github.com/codekiln/dotfiles/pull/244): garden buffers fold with `vim.lsp.foldexpr()` and open `collapsed:: true` blocks closed. Applied with chezmoi; archived in [PR #245](https://github.com/codekiln/dotfiles/pull/245).
			- [PR #677](https://github.com/codekiln/logseq-gardener/pull/677): `((` completion offers blocks without an id after three characters and writes a new `id::` where Logseq writes one. `((the` answers in 65 ms on this garden.
			- The earlier log is a comment on [Issue #671](https://github.com/codekiln/logseq-gardener/issues/671).
