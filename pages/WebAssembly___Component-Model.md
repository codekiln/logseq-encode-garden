logseq-entity:: [[Logseq/Entity/Standard]]
see-also:: [[WebAssembly]], [[WASI]], [[Bytecode-Alliance]]

- # [WebAssembly Component Model](https://component-model.bytecodealliance.org/)
	- "A broad-reaching architecture for building interoperable WebAssembly libraries, applications, and environments" ([Component Model book](https://component-model.bytecodealliance.org/)). A component wraps [[WebAssembly]] modules and declares the typed interfaces it imports and exports, so components written in different languages can call each other.
	- Repository: [WebAssembly/component-model](https://github.com/WebAssembly/component-model), with 1,397 [[GitHub/Star]]s on [[2026-12-20 Sun]].
	- ## Status
		- Developed by [[W3C/WebAssembly-Community-Group]] "incrementally as part of WASI 'Developer Preview' releases"; the repository will later hold a formal spec and reference interpreter ([README](https://github.com/WebAssembly/component-model/blob/main/README.md)).
	- ## WIT
		- "The Wasm Interface Type (WIT) format is an IDL to provide tooling for the WebAssembly Component Model" ([WIT.md](https://github.com/WebAssembly/component-model/blob/main/design/mvp/WIT.md)). [[WASI]] 0.2 and later publish their interfaces as WIT packages.
		- Bindings generators read WIT, such as the [[Bytecode-Alliance]]'s wit-bindgen for guest languages and jco for JavaScript.
	- ## Implementations
		- [[Wasmtime]] runs components. Rust's `wasm32-wasip2` and `wasm32-wasip3` targets in [[Rust/Target/wasm32]] emit them.
