logseq-entity:: [[Logseq/Entity/Software/Plugin]]
see-also:: [[mermaid-ascii]]

- # [ascii-mermaid.nvim](https://github.com/toboriak/ascii-mermaid.nvim)
	- Draws each ```` ```mermaid ```` block in a Markdown buffer as text, using [[mermaid-ascii]], in virtual lines under the closing fence. The source is untouched.
	- `:AsciiMermaidToggle` shows or hides the drawings in the current buffer, and attaches to the buffer first when needed. `auto_attach = false` keeps it off until then.
	- Uses `mermaid-ascii` from the plugin's own `bin/` folder when its build script put it there, otherwise from `PATH`.
