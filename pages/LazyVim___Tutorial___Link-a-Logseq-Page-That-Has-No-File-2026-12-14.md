- ## Try it: link a page that doesn't have a file yet
	- Use [Logseq Gardener v0.0.114](https://github.com/codekiln/logseq-gardener/releases/tag/v0.0.114) or newer and the [documented Neovim setup](https://github.com/codekiln/logseq-gardener/blob/main/logseq-gardener-docs/pages/lsg___How%20To___Edit%20a%20Garden%20in%20Neovim.md). From the same terminal that starts LazyVim, run `lsg --version`. An older executable on PATH can attach normally and still omit link-only pages.
	- Make a disposable practice garden on your Mac:
	- ```sh
	  practice=$(mktemp -d)
	  mkdir -p "$practice"/{logseq,pages,journals}
	  printf '%s\n' '{:file/name-format :triple-lowbar}' > "$practice/logseq/config.edn"
	  printf '%s\n' '- A link to [[Deno Deploy]], which has no file yet.' > "$practice/journals/2026_12_14.md"
	  printf '%s\n' '- Practice here' > "$practice/pages/Garden.md"
	  cd "$practice" && nvim pages/Garden.md
	  ```
	- In LazyVim, use `<Space>cl` (or `:LspInfo`) to check that `logseq_gardener` attached. On a new line, type `- [[Deno` in Insert mode. Choose **Deno Deploy** from your completion menu; the server supplies the detail `linked, no file yet`. After accepting, the line should say `- [[Deno Deploy]]`.
	- Press Esc, put the cursor inside the link, and try `gd`. It should open a buffer for `pages/Deno Deploy.md` even though the file doesn't exist yet. Quit with `:qa!` if you're just practicing. Only save if you actually want the new page.
	- If your menu doesn't open, try its configured completion trigger. To check navigation apart from a mapping conflict, use `:lua vim.lsp.buf.definition()` on the link. If you configured `:LsgJournal`, the same workflow works from an open journal; that command is optional, not a built-in LazyVim command.
	- **Verification boundary:** The exact completion result, inserted text, and definition buffer passed in headless Neovim. A second headless run with an isolated LazyVim/blink.cmp profile also confirmed LSP attachment, the completion item and its detail, and opening an unsaved definition buffer. The rendered completion menu, acceptance key, and actual `gd` mapping were not exercised.
- ## December 14 workday report
	- **Already available:** [v0.0.114](https://github.com/codekiln/logseq-gardener/releases/tag/v0.0.114) contains the link-only completion change from [#1010](https://github.com/codekiln/logseq-gardener/pull/1010). Today's work tests that workflow; it is not a new release or evidence that every Logseq workflow works in LazyVim.
	- **In review:** [Draft PR #1021](https://github.com/codekiln/logseq-gardener/pull/1021), for [#1014](https://github.com/codekiln/logseq-gardener/issues/1014) and part of [#1004](https://github.com/codekiln/logseq-gardener/issues/1004). Claude added a synthetic garden and `mise run lsp:journeys --check` on the branch. The test samples names from journals, works on a copy, and explicitly selects the freshly built binary. An earlier failure turned out to be Neovim launching the older global executable.
	- **Passed:** 16 fixture assertions across four names, eight Python guard tests, strict OpenSpec validation, Markdown lint, and [GitHub CI](https://github.com/codekiln/logseq-gardener/actions/runs/49384355582). The PR's docs and release-check workflows also passed; that release workflow run was a PR check, not a publication.
	- **Still open:** confirm the actual completion popup and acceptance key on the real LazyVim profile, then cover another full user journey rather than a checklist of capabilities. PR #1021 was not merged, and we did not cut a release. No private garden content was used in testing, and the live editor configuration was untouched.
