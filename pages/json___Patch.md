logseq-entity:: [[Logseq/Entity/Standard]]

- # [RFC 6902 JSON Patch](https://www.rfc-editor.org/rfc/rfc6902)
	- A patch is a list of operations, each with a JSON Pointer path: `add`, `remove`, `replace`, `move`, `copy` and `test` (section 4).
	- `add` at an array index inserts and shifts the rest right, and the index `-` appends (section 4.1), so running the same `add` twice inserts twice.
	- `test` succeeds only when the value at the path equals the given value (section 4.6), and when any operation fails, "application of the entire patch document SHALL NOT be deemed successful" (section 5).
	- Compare [[json/Merge-Patch]].
