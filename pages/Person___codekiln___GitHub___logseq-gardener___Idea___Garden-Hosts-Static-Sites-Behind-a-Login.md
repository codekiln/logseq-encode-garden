see-also:: [[Person/codekiln/GitHub/logseq-gardener]], [[Person/codekiln/GitHub/logseq-gardener/Idea/Custom-Block-and-Static-Site-Rendering]], [[Person/codekiln/GitHub/logseq-gardener/Idea/Rust-Desktop-App-with-Neovim-at-a-Block]], [[Cloudflare]]

- # Garden Hosts Static Sites Behind a Login
	- ## [[My Notes]] [[2026-12-16 Wed]]
		- My other project, [sitesync](https://github.com/codekiln/sitesync), is a provider-neutral publishing framework for Claude artifacts and sites. It plans its own backend, probably on [[Cloudflare]] at first, and compatible with other backends and platforms as a service.
		- I want a Logseq garden to host small web apps and static sites, so it's a Logseq garden plus a thing that can host little static sites.
		- A single block might hold an iframe, or a reference to a site kept next to it in the code, with a modular renderer for that block. That's the thing I like about Logseq, is that each block can have its own renderer.
		- Eventually: deploy these static sites behind a login, and have people basically just pay for the machinery underneath, even if you're self-hosting.
	- ## [[AI/Response]]
		- sitesync today publishes one site to GitHub Pages, Claude artifacts and ChatGPT Sites, and keeps the rows readers write in git as `data/<collection>.jsonl`. Each site declares its copies and collections in a `sitesync.json` manifest, and each host is reached through a separate adapter program ([sitesync README](https://github.com/codekiln/sitesync/blob/main/README.md)). A garden backend would be one more adapter.
		- The block renderer is the same hook as in [[Person/codekiln/GitHub/logseq-gardener/Idea/Custom-Block-and-Static-Site-Rendering]], which proposes a folder of HTML beside the page that lsg copies into the site and shows in an iframe.
