logseq-entity:: [[Logseq/Entity/Question]]

- # What does dependent typing mean?
	- ## [[AI Answer]]
		- **Short answer:** A type can mention a value. A vector can carry its exact length in its type, and an append function can promise that its result’s length is the sum of the inputs’ lengths. [[Answer/Official]] from [Lean’s indexed families](https://lean-lang.org/functional_programming_in_lean/Programming-with-Dependent-Types/Indexed-Families/).
		- [[Programming/Language/Concept/Type/Dependent]] compares the idea with static, dynamic, gradual, generic, refinement, structural, and nominal typing. The key distinction: these are not all alternatives. Static versus dynamic is about **when** checks happen; dependent typing is about **what a type can say**.
		- In Rattle’s [vector example](https://github.com/anthropics/rattle#overview), the caller establishes that an index is in bounds, and the contract also specifies which element comes back.
