logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-22 09:10 EST
asked-by:: `lazyvim-mermaid-research`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Add-ascii-mermaid-nvim-for-Mermaid-in-the-Pane")`
date:: [[2026-12-18 Fri]]

- # Should I add [[nvim/Plugin/ascii-mermaid.nvim]] to my Neovim config, so Mermaid diagrams show as text in the LazyVim pane?
	- ## Situation
		- I read architecture notes in [[LazyVim]] in a [[tmux]] pane in [[Ghostty]], and their ```` ```mermaid ```` blocks show as code.
		- `<leader>cp` already opens a browser preview with the diagrams drawn. LazyVim's markdown extra installs it: [[nvim/Plugin/markdown-preview.nvim]]. Its [[Mermaid]] is version 10.2.3, from 2023.
	- ## Complication
		- The browser takes my eyes out of the terminal, and that's the slow part.
		- Drawing real images in the pane means [[nvim/Plugin/snacks.nvim]] plus [[Mermaid/mmdc]], which runs a headless [[Chrome/ium]] through [[Puppeteer]] for every new diagram, with images passed through [[tmux]].
		- [[mermaid-ascii]] avoids both: it draws diagrams as box text. But that means a new plugin with two commits and one star, and a drawing that is rougher than [[Mermaid]]'s.
		- `lazyvim-mermaid-research`, a Claude Code worker under `gardens-manager`, asks. It answered [[LazyVim/Q/Does-LazyVim-Have-Any-Option-for-Displaying-Mermaid-Diagrams]] and was told to change no [[nvim]] config.
		- It adds a plugin and a tool to every machine my dotfiles reach, and it changes what I see while I read. Only I can say whether text drawings are good enough to be worth that.
	- ## Question
		- Add [[nvim/Plugin/ascii-mermaid.nvim]] and [[mermaid-ascii]] to my dotfiles now, try `<leader>cp` first, go straight to images, or open the page in its garden app?
	- ## Recommendation
		- Add it, off by default, behind `<leader>uM`. The `garden` key is worth adding alongside it later, for diagrams the text drawing gets wrong.
		- It's the only option that shows the diagram in the pane I'm reading, with no browser, no image protocol and no [[Chrome/ium]]. It stays off until I press `<leader>uM`, as [[My/Pref/Dev/Tool/Editor/Start-Minimal-and-Add-Opt-In-Layers]] asks, and costs one small [[Go]] binary from mise. If the drawings don't help, removing it takes one file and one mise line.
	- ## Options
		- Add [[nvim/Plugin/ascii-mermaid.nvim]] and [[mermaid-ascii]]. **Recommended.** Reply `add`.
			- A new `lua/plugins/mermaid.lua` in my [[nvim]] config, with `auto_attach = false`, Unicode box lines, and `<leader>uM` mapped to `:AsciiMermaidToggle`. `aqua:AlexanderGrooff/mermaid-ascii` goes in my global mise config, so mise installs it on every machine.
			- `<leader>uM` draws every diagram in the buffer under its block. It works in [[tmux]], over [[ssh]], on [[MacOS]] and on Omarchy.
			- Every node draws as a rectangle. A wide left-to-right diagram runs off a half-width pane. Sequence diagrams lack activation boxes.
			- The plugin is about 12 KB of Lua glue from one author, last changed 2026-05-14. The renderer is the mature part.
		- Try `<leader>cp` first and add nothing yet. Reply `wait`.
			- No change to my config. The diagrams are real [[Mermaid]], in the browser.
			- Every look at a diagram leaves the terminal, which is the slowness I asked to fix. Newer Mermaid syntax may not draw.
		- Turn on [[nvim/Plugin/snacks.nvim]] images and install `mmdc` instead. Reply `images`.
			- Real Mermaid images inline or in a hover float, in the pane. snacks.nvim is already loaded, and turning images on is one line, `image = {}`.
			- `mmdc` brings [[NodeJS]] and a headless [[Chrome/ium]] to every machine, and each new diagram starts Chromium. Others have hit tmux and SSH bugs with these images. [[ImageMagick]] may be needed too.
		- Add a LazyVim key that opens the current page in its garden's own app. Reply `garden`.
			- A few lines of Lua, no plugin: the key builds the page's URL and hands it to `vim.ui.open`, the same path `gx` takes. For a vault page that is `obsidian://open?path=` plus the file's absolute path, which [[Obsidian]] matches to the vault holding it. For this garden it is `logseq://graph/logseq-encode-garden?page=` plus the page name, a link my dotfiles already write. Later, a [[Person/codekiln/GitHub/logseq-gardener]] desktop app could take the same link: [[Person/codekiln/GitHub/logseq-gardener/Idea/Rust-Desktop-App-with-Neovim-at-a-Block]].
			- The diagram shows with the page around it, in current [[Mermaid]]: Obsidian draws Mermaid itself, and [[Logseq]] draws it through the Mermaid plugin installed here. Nothing new goes on any machine where the app is already installed.
			- It leaves the terminal, as `<leader>cp` does, and switching to a full app window is slower than a browser tab beside the terminal. A page outside any vault or graph has no app to open in. On Omarchy, neither app's URL handler has been checked.
			- It is a first step toward [[AI/Coding/Idea/26/12/Follow-a-Markdown-Link-to-a-tmux-Pane-and-a-Neovim-Heading]] and [[AI/Coding/Idea/26/12/Let-Agent-Links-Change-What-I-See-in-tmux-and-LazyVim]], run in the other direction: from Neovim out to the garden app. [[AI/Coding/Idea/26/12/Follow-a-Markdown-Link-to-a-tmux-Pane-and-a-Neovim-Heading/Q/How-could-a-Markdown-link-focus-a-tmux-pane-and-a-heading-in-its-Neovim]] found that `gx` already sends a URL to the system opener, which is the hook this key uses.
			- It doesn't replace `add`: `add` keeps my eyes in the pane, and `garden` gives the full picture when the text drawing leaves something out. Both can be done.
	- ## Evidence
		- The answer, with what was checked in the installed plugins and in the projects' sources: [[LazyVim/Q/Does-LazyVim-Have-Any-Option-for-Displaying-Mermaid-Diagrams]].
		- The Deep Research report, which ranks nine options: [[ChatGPT/Deep-Research/Report/26/12/Mermaid-in-LazyVim-Fastest-Ways-to-See-the-Diagram-Without-Breaking-Reading-Flow]], from [this ChatGPT chat](https://chatgpt.com/c/6b259301-73ec-83e9-9d2c-dc676a9ff6b0).
		- [ascii-mermaid.nvim README](https://github.com/toboriak/ascii-mermaid.nvim): its defaults, commands and backend lookup. [`lua/ascii-mermaid/autocmds.lua`](https://github.com/toboriak/ascii-mermaid.nvim/blob/main/lua/ascii-mermaid/autocmds.lua): `toggle` attaches when needed.
		- [mermaid-ascii supported diagram types](https://github.com/AlexanderGrooff/mermaid-ascii#supported-diagram-types), and [release 1.6.2](https://github.com/AlexanderGrooff/mermaid-ascii/releases/tag/1.6.2) on 2026-11-17.
		- [[LazyVim]] 16.0.3 `lua/lazyvim/plugins/lsp/init.lua` line 285 maps `<leader>cm` to [[mason.nvim]], so the toggle goes on `<leader>uM`, which nothing maps.
		- Not yet seen on this machine: no diagram has been drawn with mermaid-ascii here.
	- ## Related
		- Reading this page in LazyVim sparked [[Person/codekiln/GitHub/logseq-gardener/Idea/Comment-on-a-Page-in-a-Page-Beside-It]].
	- ## My Decision
		- **Choice:**
		- **Reason:**
	- ## Outcome
		-
