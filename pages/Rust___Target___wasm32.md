logseq-entity:: [[Logseq/Entity/Software/Feature]]
see-also:: [[WebAssembly]], [[WASI]], [[wasm-bindgen]]

- # [Rust wasm32 targets](https://doc.rust-lang.org/rustc/platform-support.html)
	- The [[Rust]] compiler's targets for 32-bit [[WebAssembly]]. All are Tier 2. Add one with `rustup target add <target>`, then build with `cargo build --target <target>`.
	- [wasm32-unknown-unknown](https://doc.rust-lang.org/rustc/platform-support/wasm32-unknown-unknown.html) "does not import any functions from the host" and is "often used when compiling to the web or JavaScript environments". [[wasm-bindgen]], [[wasm-pack]], [[Trunk-rs]] and [[Leptos]] build for it.
	- [wasm32v1-none](https://doc.rust-lang.org/rustc/platform-support/wasm32v1-none.html) imports nothing and enables no features past WebAssembly Core 1.0. No `std`.
	- [wasm32-wasip1](https://doc.rust-lang.org/rustc/platform-support/wasm32-wasip1.html) targets [[WASI]] 0.1, importing its functions from `wasi_snapshot_preview1`.
	- [wasm32-wasip2](https://doc.rust-lang.org/rustc/platform-support/wasm32-wasip2.html) targets WASI 0.2 and emits a [[WebAssembly/Component-Model]] component.
	- [wasm32-wasip3](https://doc.rust-lang.org/rustc/platform-support/wasm32-wasip3.html) targets WASI 0.3, first stable in Rust 1.100.0.
	- Hosts such as [[Wasmtime]] run the WASI targets; a browser runs `wasm32-unknown-unknown` through [[WebAssembly/JavaScript-Interface]].
