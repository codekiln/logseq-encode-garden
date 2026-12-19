logseq-entity:: [[Logseq/Entity/Question]], [[Logseq/Entity/Card]]
see-also:: [[My/Pref/Dev/Tool/Editor/Start-Minimal-and-Add-Opt-In-Layers]], [[ChatGPT/Deep-Research/Report/26/12/Mermaid-in-LazyVim-Fastest-Ways-to-See-the-Diagram-Without-Breaking-Reading-Flow]]

- # Does [[LazyVim]] have any option for displaying [[Mermaid]] diagrams?
	- [[My Note]] [[2026-12-18 Fri]]
		- I was reading a Markdown note with Mermaid diagrams in LazyVim, and the diagrams showed as code.
		- > when I'm reading architectural reports in LazyVim, I need to be able to really quickly see a mermaid diagram.
	- ## [[AI Answer]]
		- **Short answer:** yes, one is already installed. `<leader>cp` in a Markdown file opens a browser preview with the [[Mermaid]] diagrams drawn. To see a diagram without leaving the [[tmux]] pane, add [[nvim/Plugin/ascii-mermaid.nvim]]. It draws each ```` ```mermaid ```` block as box-drawing text right under the block, and one key turns it on and off.
		- ### Try now: `<leader>cp`, the browser preview you already have
			- **What you see:** the whole page in your browser, with real [[Mermaid]] SVG, scrolling along as you move in [[nvim]]. `<leader>cp` again closes it.
			- **Why it fits:** nothing to install or configure. [[LazyVim]]'s markdown extra, which your config enables, installs [[nvim/Plugin/markdown-preview.nvim]] and maps the key to `:MarkdownPreviewToggle`.
			- **Cost:** your eyes leave the terminal for a browser window. Its Mermaid is old: the bundled `app/_static/mermaid.min.js` is Mermaid 10.2.3, and the plugin's last commit is from 2023-10-17. Flowcharts and sequence diagrams draw fine. Syntax added in Mermaid 11 does not.
		- ### Add: `ascii-mermaid.nvim`, to see diagrams as text in the pane
			- **What you see:** the diagram drawn in box-drawing characters as virtual lines under the closing fence. The source stays untouched, and the text scrolls with the buffer like any other text.
			- **Why it fits:**
				- You never leave the pane. There is no image protocol to pass through [[tmux]], so it works the same in [[Ghostty]], in tmux, over [[ssh]], on [[MacOS]] and on Omarchy.
				- It stays off until you press its `<leader>u` toggle, like spell checking in [[My/Pref/Dev/Tool/Editor/Start-Minimal-and-Add-Opt-In-Layers]].
				- One small [[Go]] binary, [[mermaid-ascii]], which is in mise's registry as `aqua:AlexanderGrooff/mermaid-ascii`. So it can live in your global mise config like your other tools, with no [[NodeJS]] or [[Chrome/ium]].
				- It reads the same plain fences [[Obsidian]] and [[QuartzMD]] read, so notes don't change.
			- **How to try it:** a lazy.nvim spec in your [[nvim]] config, such as `lua/plugins/mermaid.lua`:
				- ~~~lua
				  return {
				    {
				      "toboriak/ascii-mermaid.nvim",
				      ft = "markdown",
				      opts = {
				        auto_attach = false,
				        -- drop the plugin's default "--ascii" to get box-drawing lines
				        backend = { args = { "-f", "-" } },
				      },
				      keys = {
				        { "<leader>uM", "<cmd>AsciiMermaidToggle<cr>", ft = "markdown", desc = "Toggle Mermaid as text" },
				      },
				    },
				  }
				  ~~~
				- Then add `"aqua:AlexanderGrooff/mermaid-ascii" = "latest"` to the global mise config, so mise installs the binary on every machine. The spec leaves out the plugin's `build` script, which downloads its own copy into the plugin folder.
				- In a Markdown file, `<leader>uM` draws every diagram in the buffer. Press it again to hide them.
				- When the text drawing leaves something out, press `<leader>cp` to see the real diagram in a browser.
			- **Limits:**
				- Nodes are all rectangles: diamonds, cylinders and other shapes draw as boxes, and there are no diagonal arrows.
				- Sequence diagrams lack activation boxes. Notes, `loop`, `alt`/`else`, `par` and `opt` work.
				- Virtual lines don't wrap. A wide `LR` diagram in a half-width tmux pane runs off the edge. Top-to-bottom diagrams, which your notes already use, fit best. mermaid-ascii takes `--max-width <columns>` if you need it.
				- The plugin is new glue code: two commits from 2026-05-14 and one star. The renderer behind it is the mature part: release 1.6.2 on 2026-11-17, about 1,600 stars, active in 2026-12.
		- ### Later, if text is not enough: [[nvim/Plugin/snacks.nvim]] images
			- snacks.nvim, which [[LazyVim]] already loads, can draw the real [[Mermaid]] image inline or in a hover float through [[tmux]] in [[Ghostty]]. It takes one line of config, `image = {}` in the snacks opts, plus [[Mermaid/mmdc]], which runs a headless [[Chrome/ium]] through [[Puppeteer]] on every new diagram. Deep Research ranked it the best in-Neovim graphics option and the heaviest dependency. Its report covers the tmux and [[ssh]] bugs others have hit.
		- ### What was checked, and what wasn't
			- **Checked**, in the installed plugins on 2026-12-18 ([[nvim]] 0.13.0, [[LazyVim]] 16.0.3, [[nvim/Plugin/snacks.nvim]] `c3c86b1`, [[Ghostty]] 1.4.0, [[tmux]] 3.8a with `allow-passthrough on`):
				- LazyVim `lua/lazyvim/plugins/extras/lang/markdown.lua` lines 76–89 install [[nvim/Plugin/markdown-preview.nvim]] and map `<leader>cp`.
				- LazyVim `lua/lazyvim/plugins/lsp/init.lua` line 285 maps `<leader>cm` to [[mason.nvim]]. The report suggests `<leader>cm`, so the toggle above uses `<leader>uM`.
				- snacks.nvim `lua/snacks/image/terminal.lua` lines 15–19 and 26–35 mark Ghostty as supporting image placeholders and wrap images for tmux passthrough. `lua/snacks/image/convert.lua` line 122 runs `mmdc` for [[Mermaid]].
			- **Checked** in the projects' own sources, read through the GitHub API on 2026-12-18:
				- The [ascii-mermaid.nvim README](https://github.com/toboriak/ascii-mermaid.nvim): its commands, its defaults, and its fallback to `mermaid-ascii` on `PATH`.
				- `lua/ascii-mermaid/autocmds.lua`: `toggle` attaches to the buffer when it isn't attached yet, so one key does both.
				- The [mermaid-ascii README](https://github.com/AlexanderGrooff/mermaid-ascii#supported-diagram-types): which diagram features are supported.
				- mermaid-ascii `pkg/graph/parse.go` accepts `flowchart TB`, and `pkg/graph/label.go` turns `<br/>` into line breaks.
				- The Deep Research report says sequence diagrams lack notes, `alt`, loops and `par`. The current mermaid-ascii README lists all four as supported.
			- **Not checked:** neither option was run on this machine. No diagram was drawn with mermaid-ascii, and `<leader>cp` was not opened. How either one looks in a half-width pane is untested.
		- Whether to add it: [[LazyVim/Decision/Add-ascii-mermaid-nvim-for-Mermaid-in-the-Pane]].
		- The [Deep Research report](https://chatgpt.com/c/6b259301-73ec-83e9-9d2c-dc676a9ff6b0) ranks nine options, including [[nvim/Plugin/mdkite.nvim]], a newer browser preview with Mermaid 12, as the replacement if `<leader>cp`'s old Mermaid falls short: [[ChatGPT/Deep-Research/Report/26/12/Mermaid-in-LazyVim-Fastest-Ways-to-See-the-Diagram-Without-Breaking-Reading-Flow]].
	- [[Keyshort]] [[LazyVim]] [[LazyVim/Keyshort]] [[LazyVim/plugins/extras/lang/markdown]]
		- **Preview the Markdown page in a browser, with its Mermaid diagrams drawn** [[Keyshort/Default]] [[Card]]
			- Shortcut: `<leader>cp` ([[Key/Space]], [[Key/C]], then P)
			- Description: toggles a browser preview of the current Markdown file that scrolls with the buffer, from [[nvim/Plugin/markdown-preview.nvim]]. It comes with LazyVim's `lang.markdown` extra, which codekiln's config enables; without that extra the key does nothing.
	- ## Deep Research prompt
		- The prompt sent to [[ChatGPT/Deep-Research]] on [[2026-12-18 Fri]]:
		- ~~~
		  I read architecture reports written in Markdown inside LazyVim, and their Mermaid diagrams show as code. Goal: from reading a Markdown file in LazyVim, see its Mermaid diagram rendered as fast as possible, with few keystrokes and without leaving my reading flow. Speed of seeing the diagram matters more than editing or exporting it.
		  
		  My setup (December 2026):
		  - Neovim 0.13.0, LazyVim (stable channel, commit 855de22), snacks.nvim (commit c3c86b1, Dec 2026), render-markdown.nvim 8.15.0, LazyVim's lang.markdown extra enabled (so markdown-preview.nvim, last commit Oct 2023 and bundling Mermaid 10.2.3, is installed with <leader>cp).
		  - Ghostty 1.4.0 as the terminal, always inside tmux 3.8a with allow-passthrough on. Neovim runs in a tmux pane next to an AI coding agent.
		  - macOS (Apple silicon) and Omarchy (Arch-based Linux, Hyprland) machines; config managed by chezmoi so it must work on both.
		  - snacks.nvim's image module is NOT enabled yet; mmdc (mermaid-cli) and ImageMagick are not installed.
		  - The same Markdown files are also read in Obsidian and published with Quartz, so the Mermaid source must stay plain fenced ```mermaid blocks; diagrams are usually top-to-bottom flowcharts and sequence diagrams.
		  
		  My priorities, in order: LazyVim and plugin defaults before customizations; declarative config over imperative code; few dependencies (a headless Chromium via puppeteer counts as a heavy dependency); works on every machine and over SSH; as an opt-in layer I can toggle rather than always-on noise.
		  
		  Please research and rank every realistic option, including at least:
		  1. snacks.nvim image module rendering ```mermaid blocks inline or in a hover float via mmdc, through tmux in Ghostty (Kitty graphics protocol, unicode placeholders). Does it actually work inside tmux in Ghostty today? Known bugs? Scrolling, redraw, pane-switch artifacts?
		  2. markdown-preview.nvim (already installed) vs peek.nvim, live-preview.nvim, markview.nvim, or other browser/webview previews: Mermaid version, maintenance status, keystrokes to see a diagram, jump to the diagram under the cursor.
		  3. Terminal ASCII/Unicode rendering of Mermaid (e.g. mermaid-ascii, beautiful-mermaid or similar) shown in a float or split, which avoids images entirely.
		  4. Anything else: image.nvim, diagram.nvim, a keymap that renders the block under the cursor to PNG and opens it in a tmux popup or Ghostty split, opening the file in Obsidian with a URI, etc.
		  
		  For each option give: what it shows and where; exact setup steps for LazyVim (lazy.nvim spec) on macOS and Arch; dependencies and their weight; keystrokes from cursor-in-file to seeing the diagram; how well it works inside tmux in Ghostty; maintenance status with dates; and known failure modes. Cite the primary source (plugin README, source file, issue, release notes) for each claim. End with a ranked recommendation of the one or two best options for my priorities, and say what you could not verify.
		  ~~~
