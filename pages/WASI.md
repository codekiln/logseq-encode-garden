logseq-entity:: [[Logseq/Entity/Standard]]
see-also:: [[WebAssembly]], [[WebAssembly/Component-Model]]

- # [WASI](https://wasi.dev/)
	- The WebAssembly System Interface: a "group of standards-track API specifications for software compiled to the W3C WebAssembly (Wasm) standard" ([wasi.dev](https://wasi.dev/)).
	- Repository: [WebAssembly/WASI](https://github.com/WebAssembly/WASI), with 5,863 [[GitHub/Star]]s on [[2026-12-20 Sun]].
	- ## Versions
		- WASI 0.1 (Preview 1) is a set of functions imported from the `wasi_snapshot_preview1` module.
		- WASI 0.2 (Preview 2), shipped January 2024, defines its interfaces in WIT on [[WebAssembly/Component-Model]].
		- WASI 0.3 (Preview 3) shipped [v0.3.0](https://github.com/WebAssembly/WASI/releases/tag/v0.3.0) on 2026-06-11; the latest release is [v0.3.3](https://github.com/WebAssembly/WASI/releases/tag/v0.3.3), 2026-12-08 ([roadmap](https://wasi.dev/roadmap)).
	- ## Maintainer
		- The WASI Subgroup of [[W3C/WebAssembly-Community-Group]].
	- ## Implementations
		- [[Wasmtime]] implements WASI and the Component Model; [[Wasmer]] runs WASI and Wasmer's own WASIX.
		- [[Rust/Target/wasm32]] has a target for each WASI version.
