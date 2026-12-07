via:: [[Markdown/Q/Can-fold-state-live-in-the-Markdown-file-so-Obsidian-Logseq-and-Neovim-show-the-same-folds-and-write-them-back]]
see-also:: [[Obsidian/Plugin/Foldstate/Security-Analysis]], [[Logseq/Block/Attribute/collapsed]], [[Obsidian/Q/Can a custom Obsidian plugin live in the same repository as its vault and be installed locally on desktop and iPhone?]]

- # [[Obsidian/Plugin/Foldstate]] or a self-written [[Obsidian]] plugin that writes [[Logseq/Block/Attribute/collapsed]]
	- Written by Claude Opus 5.5 on [[2026-12-07 Mon]], from Foldstate 1.0.3's source and [[Markdown/Q/Can-fold-state-live-in-the-Markdown-file-so-Obsidian-Logseq-and-Neovim-show-the-same-folds-and-write-them-back]].
	- ## The two markers
		- | | Folded heading | Folded list item | Read by |
		  | --- | --- | --- | --- |
		  | `%% fold %%` (Foldstate) | `## Heading %% fold %%` | not written | Foldstate, [Creases](https://github.com/liamcain/obsidian-creases), [[nvim]] with [dotfiles#353](https://github.com/codekiln/dotfiles/pull/353) |
		  | `collapsed:: true` (Logseq) | `- # Heading` then `collapsed:: true` on the next line | `collapsed:: true` on the next line | [[Logseq]], [Logseq Style Fold](https://github.com/matsurimw/logseq-style-fold), [[nvim]] today through `lsg lsp`, writing with dotfiles#353 |
		- `%% fold %%` is an Obsidian comment, so Obsidian hides it in Reading view. Logseq, GitHub and Neovim show it as text.
		- The `collapsed:: true` marker is a Logseq block property, so Logseq hides it. In Obsidian it is a line of text inside the list item, which a plugin has to hide in Live Preview and Reading view.
	- ## In a Logseq garden
		- Every page is a bullet outline, and a heading is a block: `- # Heading`. Foldstate marks only lines that start with `#`, so on an outline page it never writes or reads a marker. It does nothing in this garden.
		- On a page written as plain headings, Foldstate would append `%% fold %%`. Logseq does not read that marker, shows it as text, and rewrites the page as a bullet outline the next time it saves the page, leaving the marker on a `- ## Heading %% fold %%` line that Foldstate then ignores.
		- The `collapsed:: true` marker under list items is the only one all three tools can share here, since Logseq reads and writes nothing else. In Obsidian a `- # Heading` line folds as a list item, so a plugin that handles list items covers the garden's headings too.
	- ## Neovim with [dotfiles#353 propose keeping Neovim fold state in the Markdown file](https://github.com/codekiln/dotfiles/pull/353)
		- The proposal wraps the fold keys (`zc`, `zo`, `za`, `zC`, `zO`, `zA`, `zM`, `zR`) and writes `collapsed:: true` where Logseq writes it in a garden, and `%% fold %%` on headings plus `collapsed:: true` under list items in an Obsidian vault.
		- Either Obsidian choice agrees with Neovim on disk. The difference is Logseq: only `collapsed:: true` gives one marker that Obsidian, Logseq and Neovim all read and write in the same file.
		- The proposal's open risk applies to an Obsidian plugin as well: inserting a line changes the fold ranges, so the plugin must map the fold through its own edit rather than recompute it afterwards.
	- ## A self-written plugin
		- ### Approach
			- Catch fold actions with a CodeMirror `EditorState.transactionFilter` registered through `registerEditorExtension`, looking for `foldEffect` and `unfoldEffect`. Obsidian has no public fold event, and this is how Foldstate does it ([src/fold-extension.ts](https://github.com/samhopwell/obsidian-foldstate/blob/1.0.3/src/fold-extension.ts#L43-L80)).
			- For a folded list item, return the fold transaction plus a change that inserts `collapsed:: true` after the block's first line and any property lines under it, indented to the block's content: the bullet's leading tabs and two spaces, as Logseq writes it. Unfolding deletes that line. Mark the change `Transaction.addToHistory.of(false)` so undo leaves the fold and the marker in step.
			- On `active-leaf-change`, call `ensureSyntaxTree`, find each `collapsed:: true` line, take its block's first line, ask `foldable(state, line.from, line.to)` for the range, and dispatch `foldEffect` with the plugin's own annotation so the filter skips its own restores. Skip blocks without children, where `foldable` returns null.
			- Write through the editor transaction while a note is open, so Obsidian saves it like typing and sync tools see one ordinary edit. Foldstate's [#23 Obsidian Sync Conflict](https://github.com/samhopwell/obsidian-foldstate/issues/23) came from writing to disk behind the open editor. Use `app.vault.process`, which reads and writes in one step, only for a note that is not open, such as a command that clears every fold in a folder.
			- Hide the `collapsed:: true` line with a `Decoration.replace` in Live Preview and a Markdown post-processor in Reading view.
		- ### Effort and upkeep
			- Foldstate is 273 lines of TypeScript plus tests; a list-item version is about the same size. Most of the work is in the edge cases Foldstate's issues already found: frontmatter, line breaks inserted above a fold, CRLF endings, and undo.
			- Upkeep is following Obsidian and CodeMirror releases. The plugin reaches the editor through `view.editor.cm`, which Obsidian does not document, so an Obsidian update can break it without notice.
			- It can live in the garden's repository as a vault-local plugin ([[Obsidian/Q/Can a custom Obsidian plugin live in the same repository as its vault and be installed locally on desktop and iPhone?]]).
		- ### Security
			- Owning the code removes the update channel: nothing new runs in the vault until codekiln changes it. The plugin still runs with Obsidian's full access to files and network, so the gain is knowing what it does, the same as pinning a reviewed release of Foldstate.
	- ## Forking Foldstate
		- Foldstate is MIT, and three of its four files carry over: the transaction filter, the restore on open, and the hiding decoration. The change is in `src/marker.ts`: match list items instead of ATX headings, and insert or delete a property line instead of a suffix. Its tests, CI and release workflow come with it.
		- A fork keeps very little shared with upstream, which marks headings only, so upstream fixes would arrive as ideas to port by hand. The fork is the self-written plugin with a head start and a license notice to keep.
		- [Logseq Style Fold](https://github.com/matsurimw/logseq-style-fold) already writes `collapsed:: true` under list items, with 96 downloads. Its source is unreviewed in this garden, and it would need the same review as Foldstate before use.
	- ## Recommendation
		- Write the plugin, starting as a fork of Foldstate 1.0.3 and changing its marker to `collapsed:: true` on list items. In a Logseq garden that is the one marker Obsidian, Logseq and Neovim can share, and Foldstate does nothing on outline pages.
		- For an Obsidian vault written in plain headings, outside any Logseq garden, Foldstate 1.0.3 is fine to install as it stands, through the mise install task that waits five days on each release.
