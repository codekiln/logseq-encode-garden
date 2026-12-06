logseq-entity:: [[Logseq/Entity/Term]]

- # Unlinked References
	- The list [[Logseq]] shows below a page, after its linked references: blocks on other pages that write the page's name or one of its aliases as plain text, without `[[ ]]` or `#`. A writer reads it to find notes that should link the page.
	- A name counts in any letter case, only as a whole word: not after a letter, digit, `#` or `[[`, and not before a letter or digit. Text inside a `:LOGBOOK:` drawer and the page's own blocks do not count.
	- Logseq 0.10.15 finds the blocks in [`get-page-unlinked-references`](https://github.com/logseq/logseq/blob/0.10.15/src/main/frontend/db/model.cljs#L1325-L1350) and offers no action to link a mention; the writer edits the block.
	- [[Person/codekiln/GitHub/logseq-gardener]]'s published site lists them below each page, and `lsg lsp` answers its `lsg.unlinkedReferences` command with them from v0.0.113. In Neovim, `:LsgUnlinked` puts them in the quickfix list.
