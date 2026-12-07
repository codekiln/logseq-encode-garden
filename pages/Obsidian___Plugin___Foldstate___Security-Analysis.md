via:: [[Markdown/Q/Can-fold-state-live-in-the-Markdown-file-so-Obsidian-Logseq-and-Neovim-show-the-same-folds-and-write-them-back]]
see-also:: [[Obsidian/Plugin/Foldstate/Trade-Offs-Against-a-Self-Written-Collapsed-Plugin]], [[My/Pref/Dev/Tool/Obsidian/Plugins in Git]]

- # Security analysis of [[Obsidian/Plugin/Foldstate]] 1.0.3
	- Read by Claude Opus 5.5 on [[2026-12-07 Mon]] from the source tarball at tag [1.0.3](https://github.com/samhopwell/obsidian-foldstate/tree/1.0.3) (commit `1c56b48`) and the release's `main.js`, without installing or running either.
	- ## Verdict
		- Safe to install as of 1.0.3. The plugin is 273 lines of TypeScript that touch only the open editor's text, make no network calls, load no Node or Electron modules, and the release `main.js` is a plain build of that source.
		- The risks left are in what it does to files, which is its job, and in future updates, which no person at Obsidian reads before they reach the vault.
	- ## Maintainer, repository and releases
		- [Sam Hopwell (samhopwell)](https://github.com/samhopwell), on GitHub since 2016, 7 public repositories, 4 followers, profile company Cybsafe Ltd. One maintainer; outside contributions come from one user, [targonix](https://github.com/targonix).
		- [samhopwell/obsidian-foldstate](https://github.com/samhopwell/obsidian-foldstate), created 2026-03-04, 2 stars, 1 fork, 4 open issues and PRs, MIT. Renovate keeps the dev tooling current. Several commits are written with Claude Code.
		- Releases: 1.0.0 on 2026-03-05, 1.0.1 on 2026-09-20, 1.0.2 and 1.0.3 on 2026-11-28, six minutes apart.
		- Every release is built by CI. The asset uploader of all four is `github-actions[bot]`, and [.github/workflows/release.yml](https://github.com/samhopwell/obsidian-foldstate/blob/1.0.3/.github/workflows/release.yml) runs `npm ci`, `npm test` and `npm run build`, then publishes `main.js`, `manifest.json` and `styles.css` with `softprops/action-gh-release@v3` whenever `manifest.json` changes on `main`.
		- The workflow pins its actions by tag rather than by commit and holds `contents: write`, so a compromised `softprops/action-gh-release` tag could change a future release. The owner can also replace release assets by hand at any time; CI provenance covers how 1.0.3 was made, not what a later download returns.
	- ## The release matches the source
		- `main.js` in release 1.0.3 has SHA-256 `7ff70f077ae7b6aacd1c6f960d35f7c3d5f0e00e916c4ceffc6484ef55dae033`, matching GitHub's digest for the asset.
		- [esbuild.config.mjs](https://github.com/samhopwell/obsidian-foldstate/blob/1.0.3/esbuild.config.mjs) bundles `src/main.ts` to CommonJS without minifying, and marks `obsidian` and every `@codemirror/*` and `@lezer/*` package external. The released file is therefore readable, and it reads function for function as the four files in `src/` with types stripped. It contains no code that is absent from the source.
		- `manifest.json` and `styles.css` in the release are identical to the tagged files. `styles.css` holds one comment.
	- ## What the code can reach
		- Imports: `obsidian`, `@codemirror/view`, `@codemirror/state`, `@codemirror/language`. The released `main.js` calls `require` for those four names only.
		- No `fetch`, `XMLHttpRequest`, `WebSocket`, `requestUrl`, `eval`, `new Function`, `require('fs')`, `child_process`, `electron`, `localStorage` or telemetry anywhere in source or build.
		- Vault reads: `app.vault.read` of the file in the active editor, after each `modify` event on that file ([src/main.ts L35-L70](https://github.com/samhopwell/obsidian-foldstate/blob/1.0.3/src/main.ts#L35-L70)).
		- Vault writes: none through the vault API. Since [c5c38f28 Write fold markers through the editor instead of the vault](https://github.com/samhopwell/obsidian-foldstate/commit/c5c38f28), the marker is inserted or removed by a CodeMirror `transactionFilter` in the same transaction as the fold ([src/fold-extension.ts L43-L80](https://github.com/samhopwell/obsidian-foldstate/blob/1.0.3/src/fold-extension.ts#L43-L80)), and Obsidian saves it like typed text. Only the open note changes, and only its heading lines.
		- Those limits come from the code, not from Obsidian. Obsidian runs every community plugin with the app's full access to files, network and installed programs, so a later version could do anything the app can.
	- ## Dependencies
		- Runtime: none bundled. The four imported packages are the copies Obsidian ships.
		- Build only: `esbuild`, `typescript`, `eslint`, `vitest`, `husky`, `lint-staged` and `obsidian` (as `latest`, held to one version by `package-lock.json`). The open [#33 Address Obsidian community review warnings](https://github.com/samhopwell/obsidian-foldstate/pull/33) reports four moderate `npm audit` findings, all in the eslint toolchain, and zero with `--omit=dev`.
	- ## Install count
		- Listed in [community-plugins.json](https://github.com/obsidianmd/obsidian-releases/blob/master/community-plugins.json) as `foldstate`, with the directory note that Obsidian staff have not manually reviewed it.
		- [community-plugin-stats.json](https://github.com/obsidianmd/obsidian-releases/blob/master/community-plugin-stats.json) on 2026-12-07: 481 downloads (1.0.0: 393, 1.0.1: 47, 1.0.2: 2, 1.0.3: 39). [Creases](https://github.com/liamcain/obsidian-creases), which reads the same marker, has 48,798.
		- The directory page rates Health "Excellent" and Review "Satisfactory", with no warnings.
	- ## Data-loss and sync issues
		- [#2 Fold marker injected into YAML frontmatter delimiter](https://github.com/samhopwell/obsidian-foldstate/issues/2): folding the properties block wrote `--- %% fold %%` and broke the frontmatter. Fixed in 1.0.1 by marking ATX heading lines only ([f159b59a](https://github.com/samhopwell/obsidian-foldstate/commit/f159b59a)).
		- [#23 Obsidian Sync Conflict](https://github.com/samhopwell/obsidian-foldstate/issues/23): 1.0.1 wrote markers to disk behind the editor, so Obsidian Sync reported "modified externally" merges and sometimes dropped a fold. Closed by 1.0.2, which writes through the editor.
		- [#27 Marker %% fold %% moves from header](https://github.com/samhopwell/obsidian-foldstate/pull/27): pressing Enter above a folded heading moved the marker onto body lines under it. Merged into 1.0.3.
		- All three were bugs in which lines get rewritten. 1.0.3 has tests for each, and none is open.
	- ## Risks that are left
		- Every fold and unfold is a content edit. Folding a heading changes the file, its modified time, the git diff and the sync payload. **Fold all headings and lists** writes a marker on every heading at once.
		- Folding on one device while editing the same heading line on another makes a real sync or merge conflict on that line, since the fold is now text.
		- If Obsidian restores its own saved folds with CodeMirror's fold effect, opening a note could write markers the user did not set. The plugin only exempts its own restores. Untested; worth checking in a scratch vault before enabling it in a garden.
		- The editor hides `%% fold %%` at the end of any line, so a marker left on a body line by a future bug would stay invisible in Live Preview.
		- Uninstalling leaves every marker in place, and the plugin has no command to remove them. Obsidian hides them as comments; Logseq, GitHub and [[nvim]] show them as text. This removes them from headings:
			- ~~~sh
			  sed -E -i '' '/^#{1,6}([[:space:]]|$)/ s/[[:space:]]*%%[[:space:]]*fold[[:space:]]*%%[[:space:]]*$//' path/to/note.md
			  ~~~
		- Updates install whatever the next GitHub release contains. Obsidian scans every version automatically for vulnerabilities and malware and shows the result as the directory scorecard, and staff review by hand only popular, featured or flagged plugins ([Plugin security](https://obsidian.md/help/plugin-security)). A plugin with 481 downloads gets the scan alone. Installing through the garden's mise task, which takes the newest release at least five days old ([[My/Pref/Dev/Tool/Obsidian/Plugins in Git]]), and comparing `main.js` with the next tag's source before updating closes most of that gap.
