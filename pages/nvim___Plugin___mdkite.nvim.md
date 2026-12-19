logseq-entity:: [[Logseq/Entity/Software/Plugin]]

- # [mdkite.nvim](https://github.com/selimacerbas/mdkite.nvim)
	- Opens the Markdown file in a browser, served from Neovim in pure Lua with no Node, and scrolls the page to the line under the cursor. It draws [[Mermaid]] diagrams as SVG you can zoom and pan.
	- Serves the page through [[nvim/Plugin/kitehost.nvim]]. The browser loads its Markdown and Mermaid libraries from CDNs. With `mermaid_renderer = "rust"`, it draws diagrams with [[mermaid-rs-renderer]] instead.
