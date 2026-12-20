alias:: [[WASM]]
logseq-entity:: [[Logseq/Entity/Standard]]
see-also:: [[W3C/WebAssembly-Working-Group]], [[W3C/WebAssembly-Community-Group]]

- # [WebAssembly](https://webassembly.org/)
	- WebAssembly, abbreviated Wasm, "is a binary instruction format for a stack-based virtual machine" ([webassembly.org](https://webassembly.org/)).
	- ## Normative links
		- [WebAssembly Core Specification](https://www.w3.org/TR/wasm-core/) is a [[W3C]] Candidate Recommendation Draft dated 2026-12-11 that "describes release 3.0 of the core WebAssembly standard". Its [editor's draft](https://webassembly.github.io/spec/core/bikeshed/) and reference interpreter live in [WebAssembly/spec](https://github.com/WebAssembly/spec).
		- [WebAssembly Core Specification 1.0](https://www.w3.org/TR/wasm-core-1/) became a W3C Recommendation on 2019-12-05.
		- The Community Group announced [Wasm 3.0 completed](https://webassembly.org/news/2025-09-17-wasm-3.0/) on 2025-09-17.
	- ## Maintainer
		- [[W3C/WebAssembly-Working-Group]] publishes the specifications; [[W3C/WebAssembly-Community-Group]] develops proposals for them.
	- ## Related standards
		- [[WebAssembly/JavaScript-Interface]] is the API a JavaScript host uses to load and run modules, as in a browser.
		- [[WASI]] gives modules outside the browser system interfaces such as files, clocks and sockets.
		- [[WebAssembly/Component-Model]] builds interoperable components from modules, with interfaces described in WIT.
	- ## Implementations
		- Runtimes outside the browser: [[Wasmtime]], [[Wasmer]].
		- Toolchain: [[Binaryen]] and its `wasm-opt` optimizer.
		- [[Rust]] compiles to WebAssembly through its [[Rust/Target/wasm32]] targets; [[wasm-bindgen]], [[wasm-pack]] and [[Trunk-rs]] connect the output to JavaScript and the web.
