see-also:: [[Person/codekiln/GitHub/logseq-gardener]], [[Knowledge/Garden/Idea/Path-Hierarchy-of-Addressable-Objects]], [[Person/codekiln/GitHub/logseq-gardener/Idea/Custom-Block-and-Static-Site-Rendering]], [[Person/codekiln/GitHub/logseq-gardener/Idea/Rust-Desktop-App-with-Neovim-at-a-Block]], [[Cloudflare]]

- # Garden Hosts Static Sites
	- ## [[My Notes]] [[2026-12-16 Wed]]
		- My other project, [sitesync](https://github.com/codekiln/sitesync), is a provider-neutral publishing framework for Claude artifacts and sites. It plans its own backend, probably on [[Cloudflare]] at first, and compatible with other backends and platforms as a service.
		- I want a Logseq garden to host small web apps and static sites, so it's a Logseq garden plus a thing that can host little static sites.
		- ### Pages and blocks
			- The default model for this should be such that a page can either be Logseq flavored Markdown, or it can be a static site. And then in addition to that, a block should be able to indicate with its Markdown a different renderer.
			- That's the thing I like about Logseq, is that each block can have its own renderer.
		- ### Accounts, gardens and sites
			- Basically, it would work a little bit like how ChatGPT sites or Claude artifacts works. You have one login, and you can publish a garden there as a site, and you can have multiple gardens as multiple sites. Within one Logseq garden, though, you can have multiple sub-sites. Maybe sites would be a first class entity in this newly redesigned Logseq world, like in addition to `pages/` `artifacts/` [`assets/`?] `whiteboards/` you'd also have `sites/`.
			- I'm not picturing different logins for each static site. I'm picturing that, like, you could, if you chose to, have something that's based on static files where it's published, but only you can see it, or the people that you share, that kind of thing.
			- People would basically just pay for the machinery underneath, even if you're self-hosting.
	- ## [[AI/Response]]
		- sitesync today publishes one site to GitHub Pages, Claude artifacts and ChatGPT Sites, and keeps the rows readers write in git as `data/<collection>.jsonl`. Each site declares its copies and collections in a `sitesync.json` manifest, and each host is reached through a separate adapter program ([sitesync README](https://github.com/codekiln/sitesync/blob/main/README.md)). A static site page in a garden could carry the same manifest.
		- The block-level renderer is the hook [[Person/codekiln/GitHub/logseq-gardener/Idea/Custom-Block-and-Static-Site-Rendering]] describes: a block's macro, fenced code language or link names the renderer that draws it.
