logseq-entity:: [[Logseq/Entity/Software/Project]]
see-also:: [[Verus]], [[Formal Verification]]

- # [Rattle](https://github.com/anthropics/rattle)
	- [[GitHub/Star]] count: 28,048 (checked [[2026-12-21 Mon]]).
	- Anthropic's Rust-like systems language for writing programs with machine-checked contracts. It is a separate language, not a verifier for existing [[Rust]] code.
	- Contracts and proofs are written in AnTT. The verified backends preserve the intermediate representation's semantics down to x86 Linux executable bytes under a formal machine model; the source-to-intermediate-representation frontend is trusted.
	- Anthropic released it as an unmaintained research preview, not for deployment or verification of untrusted code.
	- [[Rattle/Q/What-Does-Dependent-Typing-Mean]]
