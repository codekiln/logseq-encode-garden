logseq-entity:: [[Logseq/Entity/Software/Project]]
date-created:: [[2017]]
see-also:: [[wasm-pack]], [[WebAssembly/JavaScript-Interface]]

- # [wasm-bindgen](https://wasm-bindgen.github.io/wasm-bindgen/)
	- Repository: [wasm-bindgen/wasm-bindgen](https://github.com/wasm-bindgen/wasm-bindgen), with 9,246 [[GitHub/Star]]s on [[2026-12-20 Sun]]. Latest release 0.2.130, 2026-10-30.
	- "A Rust library and CLI tool that facilitate high-level interactions between Wasm modules and JavaScript." A `#[wasm_bindgen]` attribute exports [[Rust]] functions and types to JavaScript and imports JavaScript and DOM APIs into Rust; the CLI generates the JavaScript glue for a module built for `wasm32-unknown-unknown` ([[Rust/Target/wasm32]]).
	- The Rust and WebAssembly working group was archived in 2024, and its `rustwasm` GitHub organization was retired in 2025. wasm-bindgen moved to its own organization with new maintainers ([Inside Rust, 2025-07-21](https://blog.rust-lang.org/inside-rust/2025/07/21/sunsetting-the-rustwasm-github-org/)).
	- [[Leptos]], [[wasm-pack]] and [[Trunk-rs]] build on it.
	- Written in [[Rust]].
