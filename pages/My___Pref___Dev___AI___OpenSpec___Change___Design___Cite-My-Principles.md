## Cite influencing `My` preferences and principles in `proposal.md` as GitHub links, not wikilinks
	- `proposal.md` ends with a `## Citations` heading listing the `My` namespace preferences and principles that shaped the proposal
	- these must be plain links to the `main` branch of [[Logseq/Encode/Garden]] on GitHub, not `[[wikilinks]]` — a wikilink only resolves inside this graph, and the change may live in a project that doesn't have it
	- build the URL from the page name: join namespace segments with `___`, URL-encode spaces as `%20`, and add `.md` under `pages/`
	- example: `My/Principle/CLI/Centricity/Offline Tools` becomes `https://github.com/codekiln/logseq-encode-garden/blob/main/pages/My___Principle___CLI___Centricity___Offline%20Tools.md`
	- link text is the logical page name (`My/Principle/CLI/Centricity/Offline Tools`), not the raw URL
	- ### What [[OpenSpec]] says
		- Read at [7413e41 docs(lifecycle): guide to running custom checks with lifecycle actions](https://github.com/Fission-AI/OpenSpec/commit/7413e4142d8e1639f03dd718f654b771cc2b874d).
		- The proposal template ends with `## Impact`; it has no citations section. ([schemas/spec-driven/templates/proposal.md:32](https://github.com/Fission-AI/OpenSpec/blob/7413e4142d8e1639f03dd718f654b771cc2b874d/schemas/spec-driven/templates/proposal.md#L32))