logseq-entity:: [[Logseq/Entity/Standard]]
see-also:: [[WebAssembly]]

- # [WebAssembly JavaScript Interface](https://www.w3.org/TR/wasm-js-api/)
	- The API through which JavaScript compiles, instantiates and calls [[WebAssembly]] modules: the `WebAssembly` namespace with `Module`, `Instance`, `Memory`, `Table` and `Global`.
	- ## Normative links
		- A [[W3C]] Candidate Recommendation Draft dated 2026-12-11, from [[W3C/WebAssembly-Working-Group]]. Its status section says the group "intends to maintain this publication in the Candidate Recommendation state" as a living standard. [Editor's draft](https://webassembly.github.io/spec/js-api/).
		- The companion [WebAssembly Web API](https://www.w3.org/TR/wasm-web-api/) covers "the integration of WebAssembly with the broader web platform", such as streaming compilation from a `fetch` response.
	- ## Implementations
		- Every major browser engine. [[wasm-bindgen]] generates the JavaScript glue that calls this API for [[Rust]] code.
