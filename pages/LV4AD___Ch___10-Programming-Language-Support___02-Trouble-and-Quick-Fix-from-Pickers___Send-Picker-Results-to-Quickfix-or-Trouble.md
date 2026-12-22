logseq-entity:: [[Logseq/Entity/Card]], [[Logseq/Entity/Keyshort]]

- ### In a [[nvim/Plugin/snacks.nvim/Picker]], 1. what [[Keyshort]] sends the results to the quickfix list, 2. what [[Keyshort]] sends them to [[nvim/Plugin/trouble.nvim]], and 3. what [[Keyshort]] picks a subset first? [[Card]]
	- 1. `<c-q>` — the `qflist` action: sends the selected items, or every item when none is selected, and opens the quickfix window
	- 2. `<a-t>` — the `trouble_open` action, from the search input
	- 3. `<Tab>` — selects the current item and moves to the next
