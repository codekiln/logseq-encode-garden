logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
asked-by:: `lazyvim-mermaid-research` in [[Claude Code]]
date:: [[2026-12-18 Fri]]

- # Should I add [[nvim/Plugin/ascii-mermaid.nvim]] to my Neovim config, so Mermaid diagrams show as text in the LazyVim pane?
	- ## Why it's mine
		- `lazyvim-mermaid-research`, a Claude Code worker under `gardens-manager`, asks. It answered [[LazyVim/Q/Does-LazyVim-Have-Any-Option-for-Displaying-Mermaid-Diagrams]] and was told to change no Neovim config.
		- It adds a plugin and a tool to every machine my dotfiles reach, and it changes what I see while I read. Only I can say whether text drawings are good enough to be worth that.
	- ## Situation
		- I read architecture notes in LazyVim in a tmux pane in Ghostty, and their ```` ```mermaid ```` blocks show as code.
		- `<leader>cp` already opens a browser preview with the diagrams drawn. LazyVim's markdown extra installs it (markdown-preview.nvim). Its Mermaid is version 10.2.3, from 2023.
	- ## Complication
		- The browser takes my eyes out of the terminal, and that's the slow part.
		- Drawing real images in the pane means snacks.nvim plus `mmdc`, which runs a headless Chromium for every new diagram, with images passed through tmux.
		- [[mermaid-ascii]] avoids both: it draws diagrams as box text. But that means a new plugin with two commits and one star, and a drawing that is rougher than Mermaid's.
	- ## Question
		- Add ascii-mermaid.nvim and mermaid-ascii to my dotfiles now, try `<leader>cp` first, or go straight to images?
	- ## Recommendation
		- Add it, off by default, behind `<leader>uM`.
		- It's the only option that shows the diagram in the pane I'm reading, with no browser, no image protocol and no Chromium. It stays an opt-in layer, per [[My/Pref/Dev/Tool/Editor/Start-Minimal-and-Add-Opt-In-Layers]], and costs one small Go binary from mise. If the drawings don't help, removing it takes one file and one mise line.
	- ## Options
		- Add ascii-mermaid.nvim and mermaid-ascii. **Recommended.** Reply `add`.
			- A new `lua/plugins/mermaid.lua` in my Neovim config, with `auto_attach = false`, Unicode box lines, and `<leader>uM` mapped to `:AsciiMermaidToggle`. `aqua:AlexanderGrooff/mermaid-ascii` goes in my global mise config instead of the plugin's build script.
			- `<leader>uM` draws every diagram in the buffer under its block. It works in tmux, over SSH, on macOS and on Omarchy.
			- Every node draws as a rectangle. A wide left-to-right diagram runs off a half-width pane. Sequence diagrams lack activation boxes.
			- The plugin is about 12 KB of Lua glue from one author, last changed 2026-05-14. The renderer is the mature part.
		- Try `<leader>cp` first and add nothing yet. Reply `wait`.
			- No change to my config. The diagrams are real Mermaid, in the browser.
			- Every look at a diagram leaves the terminal, which is the slowness I asked to fix. Newer Mermaid syntax may not draw.
		- Turn on snacks.nvim images and install `mmdc` instead. Reply `images`.
			- Real Mermaid images inline or in a hover float, in the pane. snacks.nvim is already loaded, and turning images on is one line, `image = {}`.
			- `mmdc` brings Node and a headless Chromium to every machine, and each new diagram starts Chromium. Others have hit tmux and SSH bugs with these images. ImageMagick may be needed too.
	- ## Evidence
		- The answer, with what was checked in the installed plugins and in the projects' sources: [[LazyVim/Q/Does-LazyVim-Have-Any-Option-for-Displaying-Mermaid-Diagrams]].
		- The Deep Research report, which ranks nine options: [[ChatGPT/Deep-Research/Report/26/12/Mermaid-in-LazyVim-Fastest-Ways-to-See-the-Diagram-Without-Breaking-Reading-Flow]], from [this ChatGPT chat](https://chatgpt.com/c/6b259301-73ec-83e9-9d2c-dc676a9ff6b0).
		- [ascii-mermaid.nvim README](https://github.com/toboriak/ascii-mermaid.nvim): its defaults, commands and backend lookup. [`lua/ascii-mermaid/autocmds.lua`](https://github.com/toboriak/ascii-mermaid.nvim/blob/main/lua/ascii-mermaid/autocmds.lua): `toggle` attaches when needed.
		- [mermaid-ascii supported diagram types](https://github.com/AlexanderGrooff/mermaid-ascii#supported-diagram-types), and [release 1.6.2](https://github.com/AlexanderGrooff/mermaid-ascii/releases/tag/1.6.2) on 2026-11-17.
		- LazyVim 16.0.3 `lua/lazyvim/plugins/lsp/init.lua` line 285 maps `<leader>cm` to Mason, so the toggle goes on `<leader>uM`, which nothing maps.
		- Not yet seen on this machine: no diagram has been drawn with mermaid-ascii here.
	- ## Related
		- Reading this page in LazyVim sparked [[Person/codekiln/GitHub/logseq-gardener/Idea/Comment-on-a-Page-in-a-Page-Beside-It]].
	- ## My Decision
		-
