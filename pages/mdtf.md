logseq-entity:: [[Logseq/Entity/Software/Project]]

- # [mdtf](https://github.com/timoreimann/mdtf)
	- [[GitHub/Star]]: 0 (checked 2026-12-21)
	- A CLI that aligns the Markdown tables in a document and leaves other text alone; reads stdin or a file, and `-w` writes the file.
	- Written in [[Go]].
	- Every table row must start and end with `|`, so it skips a Logseq table whose first row sits on a bullet. Its fence check doesn't recognize a fence that opens on a bullet line, and it deletes cells past the header's count; tested on [[Markdown/Tool/Evaluation/Linters and Auto-Formatters for Table Alignment and Code Blocks]].
	- Covered in [[Markdown/Tool/Report/26/12/Markdown-Table-Alignment-for-Logseq-Obsidian-and-Neovim-Without-Touching-Anything-Else]]
