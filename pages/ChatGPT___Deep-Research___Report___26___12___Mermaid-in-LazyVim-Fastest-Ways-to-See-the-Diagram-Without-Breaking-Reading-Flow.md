logseq-entity:: [[Logseq/Entity/ChatGPT/Deep-Research/Report]]
cgpt-link:: https://chatgpt.com/c/6b259301-73ec-83e9-9d2c-dc676a9ff6b0
date-created:: [[2026-12-18 Fri]]
see-also:: [[LazyVim/Q/Does-LazyVim-Have-Any-Option-for-Displaying-Mermaid-Diagrams]], [[Mermaid/mmdc]]
- # Mermaid in LazyVim: Fastest Ways to See the Diagram Without Breaking Reading Flow
	- ## Summary
		- The report recommends two things:
			- Add [[nvim/Plugin/ascii-mermaid.nvim]]. It draws each [[Mermaid]] block as box text right under the block, in the [[nvim]] pane, using [[mermaid-ascii]]. It needs no browser and no images, so it works in [[tmux]] and over [[ssh]].
			- Keep `<leader>cp`, which [[LazyVim]] already maps to [[nvim/Plugin/markdown-preview.nvim]]. When the text drawing leaves something out, press it to see the real diagram in a browser.
		- For real images inside Neovim, it picks [[nvim/Plugin/snacks.nvim]]'s image module. [[nvim/Plugin/image.nvim]] with [[nvim/Plugin/diagram.nvim]] does the same job with two more plugins. Both routes need [[Mermaid/mmdc]], which runs a headless browser, [[Chrome/ium]], through [[Puppeteer]].
		- To replace `<leader>cp` with a browser preview that has current Mermaid, it picks [[nvim/Plugin/mdkite.nvim]]. [[nvim/Plugin/live-preview.nvim]] and [[nvim/Plugin/peek.nvim]] rank below it.
		- [[nvim/Plugin/markview.nvim]] and [[nvim/Plugin/render-markdown.nvim]] format Markdown in the buffer and show a Mermaid block as code.
		- The report was out of date on one point. It says mermaid-ascii skips sequence-diagram notes, `alt`, loops and `par`, but its README lists all four as supported.
	- ## Ranking
		- The ranking weighs, in order: [[LazyVim]] defaults, how few dependencies an option adds, whether it works over [[ssh]], and whether it can stay off until asked for. How faithfully it draws [[Mermaid]] comes after those. The option that fits a terminal best draws the least of Mermaid's syntax.
		- 1. [[nvim/Plugin/ascii-mermaid.nvim]] with [[mermaid-ascii]]
			- Seeing a diagram while reading: excellent. Dependencies: one small binary. In [[tmux]] and [[Ghostty]]: excellent. Over SSH: excellent. How much of Mermaid it draws: some.
		- 2. [[nvim/Plugin/markdown-preview.nvim]], already installed
			- Seeing a diagram while reading: good. Dependencies: already installed. In tmux and Ghostty: draws in a browser. Over SSH: fair. How much of Mermaid it draws: all of Mermaid 10.2.3, an old version.
		- 3. [[nvim/Plugin/mdkite.nvim]]
			- Seeing a diagram while reading: good. Dependencies: a browser. In tmux and Ghostty: draws in a browser. Over SSH: good, through an SSH tunnel. How much of Mermaid it draws: all of current Mermaid.
		- 4. [[nvim/Plugin/snacks.nvim]] images with [[Mermaid/mmdc]]
			- Seeing a diagram while reading: excellent once a diagram is cached. Dependencies: heavy. In tmux and Ghostty: good, with known bugs. Over SSH: good, with known bugs. How much of Mermaid it draws: all of it.
		- 5. [[nvim/Plugin/diagram.nvim]] with [[nvim/Plugin/image.nvim]] and [[Mermaid/mmdc]]
			- Seeing a diagram while reading: excellent. Dependencies: heavy, plus two plugins. In tmux and Ghostty: good; its docs name [[Kitty]], and Ghostty speaks the same protocol. Over SSH: fair to good. How much of Mermaid it draws: all of it.
		- 6. [[nvim/Plugin/live-preview.nvim]]
			- Seeing a diagram while reading: good. Dependencies: a browser. In tmux and Ghostty: draws in a browser. Over SSH: fair. How much of Mermaid it draws: all of it.
		- 7. [[nvim/Plugin/peek.nvim]]
			- Seeing a diagram while reading: good. Dependencies: [[Deno]] and a browser or webview. In tmux and Ghostty: draws in a browser. Over SSH: poor to fair. How much of Mermaid it draws: all of an unknown version.
		- 8. [[nvim/Plugin/mermaider.nvim]]
			- Seeing a diagram while reading: good. Dependencies: heavy. In tmux and Ghostty: Ghostty is undocumented. Over SSH: fair. How much of Mermaid it draws: all of it.
		- 9. [[nvim/Plugin/markview.nvim]] or [[nvim/Plugin/render-markdown.nvim]] alone
			- Both are in the buffer, need nothing extra and work everywhere. Neither draws diagrams.
	- ## Text in the terminal
		- ### [[nvim/Plugin/ascii-mermaid.nvim]]
			- The plugin finds ```` ```mermaid ```` blocks with the Markdown Tree-sitter parser, sends each one to [[mermaid-ascii]], and shows the result under the closing fence as Neovim virtual lines. The Markdown file stays unchanged. Its README says it works in any terminal, tmux and SSH included, because it uses no graphics protocol. It hashes each block and reuses the cached drawing when the block hasn't changed. [^1]
			- A spec that keeps it off until asked for:
				- ~~~lua
				  return {
				    {
				      "toboriak/ascii-mermaid.nvim",
				      ft = "markdown",
				      build = "./scripts/install_backend.sh",
				      opts = {
				        auto_attach = false,
				      },
				      keys = {
				        {
				          "<leader>cm",
				          "<cmd>AsciiMermaidAttach<cr>",
				          ft = "markdown",
				          desc = "Attach ASCII Mermaid",
				        },
				        {
				          "<leader>cM",
				          "<cmd>AsciiMermaidToggle<cr>",
				          ft = "markdown",
				          desc = "Toggle ASCII Mermaid",
				        },
				      },
				    },
				  }
				  ~~~
				- [[LazyVim]] already maps `<leader>cm` to [[mason.nvim]]. [[LazyVim/Q/Does-LazyVim-Have-Any-Option-for-Displaying-Mermaid-Diagrams]] uses `<leader>uM` with `:AsciiMermaidToggle`, which attaches on its first press.
			- Its defaults are `enabled = true`, `auto_attach = true`, a 400 ms wait after edits, and `mermaid-ascii --ascii -f -` as the command. It adds `:AsciiMermaidToggle`, `:AsciiMermaidRender`, `:AsciiMermaidEnable`, `:AsciiMermaidDisable` and `:AsciiMermaidAttach`. With `auto_attach = false` it draws nothing until you attach it to a buffer. [^1]
			- Its `build` script installs mermaid-ascii into the plugin's own `bin/` folder, so neither machine needs a package manager step. With [[Go]] on the `PATH` it builds `github.com/AlexanderGrooff/mermaid-ascii@latest`; otherwise it downloads the release binary for Linux or [[MacOS]], `arm64` included. The same spec works on Apple silicon and on [[Arch]], which suits [[chezmoi]]. [^1]
			- One key, such as `<leader>uM`, draws the diagrams the first time you want them in a buffer. They then appear under their blocks, and unchanged blocks come from the cache. You don't switch panes, focus a browser, open a [[tmux]] popup or send an image. The report found no published timing on macOS or Arch, so it gives no number. [^1]
			- mermaid-ascii is maintained: release 1.6.2 came out on November 17, 2026, with recent fixes to its flowchart parser. [^5]
			- The plugin draws what mermaid-ascii can draw: flowcharts and sequence diagrams. Its README says layout quality and syntax coverage depend on mermaid-ascii. [^1] It suits top-to-bottom architecture flowcharts. For sequence diagrams the report lists notes, `alt`/`else`, loops and `par` as missing, but the current mermaid-ascii README marks them supported and lists only activation boxes as missing. Use it to see a diagram fast, and use a browser preview when you need every [[Mermaid]] feature.
		- ### [[mermaid-ascii]]
			- A [[Go]] program with release binaries for [[MacOS]] and Linux, released as recently as November 2026. [^1] [^5]
			- Drawing diagrams as text means:
				- no terminal graphics protocol, [[ImageMagick]], [[Puppeteer]], [[Chrome/ium]] or browser;
				- nothing to pass through [[tmux]] and nothing to forward over [[ssh]];
				- the drawing scrolls and redraws with the [[nvim]] window like any text;
				- unchanged blocks come from the plugin's cache. [^1]
			- That's why it ranks first while drawing less of [[Mermaid]].
		- ### [[beautiful-mermaid]]
			- A [[TypeScript]] library with no DOM dependency that draws SVG or ASCII and Unicode text. It handles several diagram types, flowcharts and sequence diagrams among them, advertises fast drawing, and was in development through 2026. [^42]
			- It has no [[nvim]] plugin comparable to [[nvim/Plugin/ascii-mermaid.nvim]]. Using it from Neovim means adding a JavaScript runtime and writing the code that finds the block and shows the result. Today ascii-mermaid.nvim is the ready-made choice.
		- ### Virtual lines or a float
			- A float would hide the drawing once dismissed, but this plugin shows virtual lines and a float would mean writing code. Virtual lines are ordinary [[nvim]] text, so they scroll, clip and switch panes the same way in [[tmux]] and over [[ssh]]. [^1]
			- Start with the plugin's own behavior. With `auto_attach = false` the drawings appear only when you ask, which covers most of what a float would give.
	- ## Images in Neovim
		- ### [[nvim/Plugin/snacks.nvim]] images
			- snacks.nvim's image module draws images in Markdown documents, inline or in a float, shows the image under the cursor on request, works over [[ssh]], detects what the terminal supports, caches converted images, and converts [[Mermaid]] with [[Mermaid/mmdc]]. It uses the [[Kitty/Graphics/Protocol]] and lists [[Ghostty]] as supported. It tries to turn on [[tmux]]'s [[tmux/Option/allow-passthrough]] itself and notes that you may need to set it by hand. [^3]
			- The smallest change turns the module on with its defaults:
				- ~~~lua
				  return {
				    {
				      "folke/snacks.nvim",
				      opts = {
				        image = {},
				      },
				    },
				  }
				  ~~~
			- Documents then show images inline where the terminal supports Unicode placeholders, and in a float otherwise. `Snacks.image.hover()` shows the image under the cursor in a float. [^3]
			- To show a diagram only when you ask:
				- ~~~lua
				  return {
				    {
				      "folke/snacks.nvim",
				      opts = {
				        image = {
				          doc = {
				            inline = false,
				            float = false,
				          },
				        },
				      },
				      keys = {
				        {
				          "<leader>ci",
				          function()
				            Snacks.image.hover()
				          end,
				          ft = "markdown",
				          desc = "Diagram/Image under cursor",
				        },
				      },
				    },
				  }
				  ~~~
			- snacks.nvim passes the Mermaid source to mermaid-cli and asks for a transparent image with theme and scale settings. It uses [[ImageMagick]] to convert images other than PNG. [^3]
			- Setup on both machines:
				- ~~~sh
				  npm install -g @mermaid-js/mermaid-cli
				  ~~~
				- On [[MacOS]], with [[Brew]]:
				- ~~~sh
				  brew install imagemagick
				  ~~~
				- On [[Arch]]:
				- ~~~sh
				  sudo pacman -S imagemagick
				  ~~~
			- mermaid-cli installs from [[npm]] and depends on [[Puppeteer]] 25.x. Homebrew's ImageMagick formula supports Apple silicon, and Arch carries `imagemagick` in Extra. [^3] [^8]
			- That's the main cost: drawing a Mermaid block means driving a browser. mermaid-cli's docs show how to reuse an installed [[Chrome/ium]] by skipping Puppeteer's download and pointing a Puppeteer config at it. [^9]
			- #### Through tmux in Ghostty
				- The documents support it, and the evidence is strong, though nobody has tested this exact set of versions. [[nvim/Plugin/snacks.nvim]] documents [[Ghostty]] and [[tmux]], and the Ghostty 1.4.0 release notes, from October 27, 2026, say its [[Kitty]] graphics support is complete, with faster image transfers and faster drawing of Unicode placeholders. [^3] [^37]
				- A snacks.nvim issue on tmux found a clean Ghostty 1.3 development build drawing placeholder images correctly inside tmux; [[WezTerm]] was the one that failed. [^11] Ghostty had a placeholder width bug with tmux in the 1.3 builds, fixed before 1.4. [^12]
				- So Ghostty 1.4, tmux and snacks.nvim work together by the evidence. No published test covers Ghostty 1.4.0, tmux 3.8a and snacks.nvim `c3c86b1` together.
				- Earlier bugs: on [[MacOS]] with Ghostty and tmux, terminal replies leaked into the buffer as text when images and tmux passthrough interacted. [^13] Over [[ssh]] with tmux, snacks.nvim misdetected tmux and passthrough and left artifacts on screen. [^14] Neither report shows the bug in December 2026 versions; they're reasons to keep images off until asked for.
				- Ghostty's Unicode placeholders scroll and redraw better than the older cursor-position method. A snacks.nvim issue about images left overlapping under tmux found WezTerm at fault and Ghostty clearing and replacing images correctly. [^15] Open reports describe images that fail to redraw after leaving and re-entering a buffer. [^16]
				- Over SSH, snacks.nvim sends the image data itself, so the image file needn't exist on the machine running the terminal. [^3] SSH with tmux on either end has caused detection bugs. [^14]
				- The first look at a diagram is slow: [[Mermaid/mmdc]] starts, [[Puppeteer]] starts [[Chrome/ium]], an image comes out, may be converted, and goes through the terminal. snacks.nvim caches converted images in [[nvim]]'s cache folder, so later looks skip most of that. [^3] Someone asked snacks.nvim for a [[Mermaid]] renderer that needs no Chromium, because mmdc is slow and heavy; it wasn't adopted. [^18] The report found no timing for these machines.
		- ### [[nvim/Plugin/diagram.nvim]] with [[nvim/Plugin/image.nvim]]
			- diagram.nvim does what [[nvim/Plugin/snacks.nvim]] does for this job. It takes [[Mermaid]] from Markdown, runs [[Mermaid/mmdc]], shows the result with image.nvim, caches the drawing, and offers `show_diagram_hover()`. Its README shows a setup that draws nothing on its own: one key with the cursor anywhere in a Mermaid block opens the diagram in its own tab, and `q` or Escape closes it. [^34]
			- A spec:
				- ~~~lua
				  return {
				    {
				      "3rd/diagram.nvim",
				      dependencies = {
				        { "3rd/image.nvim", opts = {} },
				      },
				      opts = {
				        events = {
				          render_buffer = {},
				          clear_buffer = { "BufLeave" },
				        },
				        renderer_options = {
				          mermaid = {
				            theme = "dark",
				            scale = 2,
				          },
				        },
				      },
				      keys = {
				        {
				          "<leader>cd",
				          function()
				            require("diagram").show_diagram_hover()
				          end,
				          mode = "n",
				          ft = { "markdown" },
				          desc = "Show Mermaid diagram",
				        },
				      },
				    },
				  }
				  ~~~
			- It needs mmdc, so the same [[npm]] and [[Puppeteer]] install applies, and image.nvim's [[Kitty]] route needs [[ImageMagick]]. [^34] [^8]
				- ~~~sh
				  npm install -g @mermaid-js/mermaid-cli
				  # macOS
				  brew install imagemagick
				  # Arch
				  sudo pacman -S imagemagick
				  ~~~
			- image.nvim has done a lot of [[tmux]] work. Its README says Kitty graphics through tmux works well, and its 2025–2026 changelog adds clipping images while scrolling, popups at the cursor, clearing and redrawing on suspend and resume, a fix for images showing across tmux sessions, a pixel-size fallback over [[ssh]], and a fix for consecutive images drawn on top of each other. [^36] Those fixes show both what it can do and how terminal images go wrong.
			- image.nvim documents Kitty with tmux. [[Ghostty]] speaks the same protocol, and Ghostty 1.4's complete support makes it likely to work, but the direct evidence is thinner than for snacks.nvim. [^37] [^36]
			- snacks.nvim is already loaded and already converts Mermaid and detects Ghostty, so adding two plugins for the same result buys little.
		- ### [[nvim/Plugin/mermaider.nvim]]
			- Draws `.mmd` files and Markdown [[Mermaid]] blocks with [[Mermaid/mmdc]], caches by content hash, and shows the PNG with [[nvim/Plugin/image.nvim]]. It offers `:MermaidToggle`, a default `<leader>mt`, commands for one block, an inline mode and a split mode. [^38]
				- ~~~lua
				  return {
				    {
				      "lancekrogers/mermaider.nvim",
				      dependencies = { "3rd/image.nvim" },
				      ft = { "mmd", "mermaid", "markdown" },
				      opts = {},
				    },
				  }
				  ~~~
			- It needs [[NodeJS]] and npx, mermaid-cli, [[ImageMagick]] and a working image.nvim. Its README names [[Kitty]] and [[WezTerm]]; [[Ghostty]] isn't mentioned. [^38]
			- It needs everything [[nvim/Plugin/snacks.nvim]] needs plus a second image plugin, with less evidence for Ghostty.
		- ### [[nvim/Plugin/image.nvim]] on its own
			- image.nvim shows the images a Markdown file links and has added popups at the cursor. Turning [[Mermaid]] source into an image takes a renderer on top: [[nvim/Plugin/diagram.nvim]], [[nvim/Plugin/mermaider.nvim]] or your own code, and then the dependency costs above apply. [^40]
		- ### Drawing the block under the cursor to PNG in a tmux popup
			- Custom code would have to find the [[Mermaid]] block around the cursor, write it to a temporary `.mmd` file, run `mmdc`, pick an image viewer, open a [[tmux]] popup or [[Ghostty]] window, and clean up files, focus and resizing.
			- It pays the same [[Puppeteer]] and [[Chrome/ium]] cost as [[nvim/Plugin/snacks.nvim]] and [[nvim/Plugin/diagram.nvim]], and rewrites the block finding, caching, error handling and terminal images those plugins have. [[Mermaid/mmdc]] writes PNG, SVG or PDF directly and converts Mermaid blocks in Markdown, so drawing is easy; the [[nvim]] and tmux side is the work. [^8]
			- It ranks below the plugins.
		- ### A Ghostty split
			- It leaves the [[nvim]] and [[tmux]] panes you work in, needs [[Ghostty]]-specific scripting, and still needs a browser or image viewer in the new split. It is hard to use on a remote machine over [[ssh]].
		- ### Opening the file in [[Obsidian]]
			- Obsidian draws [[Mermaid]] well and shows the whole page, but it is a separate desktop app. It helps on your own machines as the place to see the full page drawn. Over [[ssh]] it needs the same files synced to your machine.
			- `<leader>cp` already opens a full drawn page in one key from [[LazyVim]], so a key for Obsidian adds little for diagrams.
	- ## Browser previews
		- ### [[nvim/Plugin/markdown-preview.nvim]]
			- [[LazyVim]]'s markdown extra installs `iamcco/markdown-preview.nvim`, runs its build step, and maps `<leader>cp` to its toggle. [^2] Most other options need installing, configuring and a new command to learn before they draw anything.
			- It shows Markdown in a normal browser, draws [[Mermaid]], updates as you type and scrolls with [[nvim]]. It uses its own bundled `mermaid.min.js`. [^20]
			- The bundled Mermaid is old. A March 2024 pull request to move to Mermaid 10.9 was never merged, later ones tried 11.x, and a 2025 issue asked for Mermaid 11 because the bundled copy had stopped being updated. [^21]
			- Setup: nothing more.
			- Keys: `<leader>cp` opens and closes it.
			- You see: the whole page in a browser with the diagrams drawn, scrolling with Neovim. [^20] No command jumps to the diagram under the cursor; scrolling with the buffer is the closest.
			- Since the browser draws the diagrams, [[tmux]] and [[Ghostty]] don't matter. Your eyes leave the terminal unless a browser window is always visible beside it.
			- Over [[ssh]], a preview server on the remote machine needs a forwarded port before your browser can reach it. The plugin documents nothing for SSH; [[nvim/Plugin/mdkite.nvim]] does.
			- The first open starts the preview server and the browser; later opens are faster. No published timing.
			- Keep it: the old Mermaid is a reason to add something beside it, and `<leader>cp` costs nothing.
		- ### [[nvim/Plugin/mdkite.nvim]]
			- The best current browser preview the report found. Its [[nvim]] side is pure Lua, it uses [[nvim/Plugin/kitehost.nvim]], and it needs no [[NodeJS]] or [[npm]]. It draws full Markdown, and draws [[Mermaid]] as SVG you can open full screen, zoom, pan, fit and export. It pushes updates with Server-Sent Events, updates the page by diffing the DOM, and scrolls the browser to the line under the cursor. [^23]
			- Its default spec:
				- ~~~lua
				  return {
				    {
				      "selimacerbas/mdkite.nvim",
				      dependencies = { "selimacerbas/kitehost.nvim" },
				      config = function()
				        require("mdkite").setup({
				          instance_mode = "takeover",
				          port = 0,
				          open_browser = true,
				          default_theme = "dark",
				          debounce_ms = 300,
				        })
				      end,
				      keys = {
				        {
				          "<leader>cp",
				          "<cmd>MdKite toggle<cr>",
				          ft = "markdown",
				          desc = "Markdown Preview",
				        },
				      },
				    },
				  }
				  ~~~
			- It needs only a browser on [[MacOS]] or [[Arch]]. Its commands are `:MdKite`, `:MdKite start`, `stop`, `refresh` and `toggle`; it maps no keys itself. [^23]
			- Its page loads Mermaid 12.4.1, well ahead of [[nvim/Plugin/markdown-preview.nvim]]'s copy. It was active through 2026, including a 2.x rename and rewrite. [^24] [^23]
			- The browser loads its Markdown, Mermaid, [[KaTeX]] and highlighting libraries from CDNs and then caches them. Its README says it runs no outside programs, which leaves the CDN fetch: a new machine with no network can't draw a preview. [^23]
			- Over [[ssh]] it can stay on localhost and be reached through a tunnel:
				- ~~~sh
				  ssh -L 8421:localhost:8421 host
				  ~~~
				- It can also listen on all addresses with a token in the URL; the project warns that this is plain HTTP. [^26]
			- The first call opens the browser, and later updates reuse that tab. [^23]
			- It can draw diagrams with [[mermaid-rs-renderer]], a [[Rust]] program the project says is about 400 times faster than drawing in the browser. [^23] That adds a renderer and a Rust build, and browser drawing is fast enough for a preview. The speed figure is the project's own.
			- If markdown-preview.nvim stops drawing newer Mermaid from [[QuartzMD]] or [[Obsidian]] notes, mdkite.nvim is the browser preview to switch to.
		- ### [[nvim/Plugin/live-preview.nvim]]
			- Serves the preview from [[nvim]], with no [[NodeJS]] or Python, and opens Markdown, HTML, AsciiDoc or SVG in a normal browser. It draws [[Mermaid]] and follows edits live. It had open feature work in December 2026. [^27]
				- ~~~lua
				  return {
				    {
				      "brianhuster/live-preview.nvim",
				      dependencies = {
				        "folke/snacks.nvim",
				      },
				      keys = {
				        {
				          "<leader>cp",
				          "<cmd>LivePreview start<cr>",
				          ft = "markdown",
				          desc = "Markdown Preview",
				        },
				      },
				    },
				  }
				  ~~~
			- `:LivePreview start` opens it. It needs a modern browser; [[Mermaid/mmdc]], [[Puppeteer]] and [[ImageMagick]] aren't involved. [^28]
			- Mermaid has broken before: in 2025 it stopped drawing after a change to the page code. [^28] The report couldn't find which Mermaid version it bundles, so [[nvim/Plugin/mdkite.nvim]] ranks above it for Mermaid, [[ssh]], zoomable diagrams and scrolling to the cursor line.
		- ### [[nvim/Plugin/peek.nvim]]
			- Updates live, scrolls with the buffer, looks like GitHub, and draws math and [[Mermaid]]. It needs [[Deno]] and opens a webview or browser. Its install step builds the page with a Deno task. [^29]
				- ~~~lua
				  return {
				    {
				      "toppair/peek.nvim",
				      event = "VeryLazy",
				      build = "deno task --quiet build:fast",
				      config = function()
				        require("peek").setup()
				        vim.api.nvim_create_user_command("PeekOpen", require("peek").open, {})
				        vim.api.nvim_create_user_command("PeekClose", require("peek").close, {})
				      end,
				      keys = {
				        {
				          "<leader>cp",
				          "<cmd>PeekOpen<cr>",
				          ft = "markdown",
				          desc = "Markdown Preview",
				        },
				      },
				    },
				  }
				  ~~~
			- On [[MacOS]], [[Brew]] packages Deno:
				- ~~~sh
				  brew install deno
				  ~~~
				- [^30] On [[Arch]], install the `deno` package.
			- It shows little upkeep: 39 commits, an open issue from September 28, 2026 about the preview failing to open, and an older issue pointing users to a maintained alternative. Mermaid issues include drawing failures on [[Windows]] and no support for newer diagrams such as `block-beta`, with users asking how to update the bundled Mermaid. [^31]
			- The report couldn't find its Mermaid version. With Deno to install and pure-Lua previews available, it adds little.
		- ### [[nvim/Plugin/markview.nvim]] and [[nvim/Plugin/render-markdown.nvim]]
			- markview.nvim is maintained; its changelog has 29.0.0 on October 8, 2026. It draws Markdown, HTML, LaTeX, Typst and AsciiDoc formatting in [[nvim]], with a hybrid editing mode and split views. [^32]
			- Its README and docs describe no [[Mermaid]] drawing. It styles a Mermaid block as code. [^33] render-markdown.nvim, which you already use, does the same.
			- Adding markview.nvim duplicates render-markdown.nvim and still shows no diagrams.
	- ## Recommended setup
		- Two steps, and nothing else at first.
		- Add the text drawing, off until you ask for it:
			- ~~~lua
			  -- lua/plugins/mermaid.lua
			  return {
			    {
			      "toboriak/ascii-mermaid.nvim",
			      ft = "markdown",
			      build = "./scripts/install_backend.sh",
			      opts = {
			        auto_attach = false,
			      },
			      keys = {
			        {
			          "<leader>cm",
			          "<cmd>AsciiMermaidAttach<cr>",
			          ft = "markdown",
			          desc = "Mermaid: terminal preview",
			        },
			        {
			          "<leader>cM",
			          "<cmd>AsciiMermaidToggle<cr>",
			          ft = "markdown",
			          desc = "Mermaid: toggle terminal preview",
			        },
			      },
			    },
			  }
			  ~~~
			- The same spec works on both machines; the plugin installs the right binary for [[MacOS]] ARM64 or Linux. [^1] `<leader>cm` is [[mason.nvim]] in [[LazyVim]], so pick another key, such as `<leader>uM`.
		- Keep LazyVim's `<leader>cp` for the browser. LazyVim's markdown extra maps it. [^2]
		- Reading then goes:
			- A simple flowchart or sequence diagram: press the key once in the buffer and read the drawing under each block. Your focus stays put, and unchanged diagrams come from the cache. [^1]
			- [[mermaid-ascii]] can't parse the syntax, or the layout is unclear: `<leader>cp` shows the diagram drawn by [[Mermaid]] in the browser. [^2] [^20]
		- If your notes start using Mermaid newer than [[nvim/Plugin/markdown-preview.nvim]]'s copy, map [[nvim/Plugin/mdkite.nvim]] to `<leader>cp` in its place. Its page uses Mermaid 12.4.1 and needs only a browser. [^24] [^23]
		- Hold off on [[Mermaid/mmdc]] and [[ImageMagick]]. Text plus the browser covers both the quick look and the full drawing with one small binary added. [[Puppeteer]] is a large cost for a third way to see a diagram the browser already shows. [^8]
		- If you later want real images in the pane, turn on [[nvim/Plugin/snacks.nvim]]'s image module. It is already loaded, documents [[Ghostty]], handles Unicode placeholders and [[ssh]], and converts Mermaid already. [^3]
	- ## What the report could and could not check
		- Checked in primary sources: [[Ghostty]] 1.4.0 implements the [[Kitty/Graphics/Protocol]] in full; [[nvim/Plugin/snacks.nvim]] supports Ghostty and [[tmux]] passthrough; its [[Mermaid]] conversion runs mmdc; [[Mermaid/mmdc]] depends on [[Puppeteer]]. Issue reports show Ghostty with tmux drawing placeholder images correctly in a snacks.nvim investigation, and earlier bugs with Ghostty and tmux and with [[ssh]] and tmux. [^37] [^3] [^18] [^8] [^11] [^13] [^14]
		- Unchecked: no upstream test or maintainer statement covers Ghostty 1.4.0, tmux 3.8a, [[nvim]] 0.13.0 and snacks.nvim `c3c86b1` together. The evidence supports "works"; nobody has shown it free of artifacts on those versions.
		- Checked: [[nvim/Plugin/image.nvim]] has fixes for clipping while scrolling, images showing across tmux sessions, consecutive images overlapping, failed terminal size queries, and pixel sizes over SSH. [^47] [^36] Unchecked: image.nvim's README names [[Kitty]] with tmux and says nothing specific about Ghostty. [^36]
		- Checked: [[LazyVim]] maps `<leader>cp` to [[nvim/Plugin/markdown-preview.nvim]], and the work to update its Mermaid has sat unmerged. [^2] The report didn't read the 10.2.3 version string from the bundle itself; that came from the question. The repository shows the bundled Mermaid is several versions behind.
		- Checked: [[nvim/Plugin/mdkite.nvim]]'s page loads Mermaid 12.4.1, its README gives SSH tunnel steps, and it runs without [[NodeJS]]. [^24] Unchecked: whether its CDN-loaded page works on a machine that has never cached it and is offline.
		- Checked: [[mermaid-ascii]]'s recent releases and the plugin's caching, install and SSH design. [^1] Unchecked: what share of real Mermaid files it draws correctly; older tests predate its newer syntax support.
		- No trusted benchmark compares first and cached drawing times for mermaid-ascii, mmdc, snacks.nvim, browser Mermaid, [[nvim/Plugin/peek.nvim]] and mdkite.nvim on Apple silicon or [[Arch]], so the report gives no timings. By how many parts each one runs: a cached drawing in Neovim is quickest, then starting a small binary, then a browser already open, and slowest a fresh mmdc that starts [[Chrome/ium]] through Puppeteer. The caching in [[nvim/Plugin/ascii-mermaid.nvim]], snacks.nvim, [[nvim/Plugin/diagram.nvim]] and [[nvim/Plugin/mermaider.nvim]] is documented; the times depend on the machine. [^1] [^3] [^34] [^38]
	- ## Footnotes
		- [^1]: https://github.com/toboriak/ascii-mermaid.nvim
		- [^2]: https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/plugins/extras/lang/markdown.lua
		- [^3]: https://github.com/folke/snacks.nvim/blob/main/docs/image.md
		- [^5]: https://github.com/AlexanderGrooff/mermaid-ascii/releases
		- [^8]: https://github.com/mermaid-js/mermaid-cli/blob/master/README.md?plain=1
		- [^9]: https://github.com/mermaid-js/mermaid-cli/blob/master/docs/already-installed-chromium.md
		- [^11]: https://github.com/folke/snacks.nvim/issues/2165
		- [^12]: https://github.com/ghostty-org/ghostty/issues/13056
		- [^13]: https://github.com/folke/snacks.nvim/issues/2766
		- [^14]: https://github.com/folke/snacks.nvim/issues/1156
		- [^15]: https://github.com/folke/snacks.nvim/issues/2196
		- [^16]: https://github.com/folke/snacks.nvim/issues/2634
		- [^18]: https://github.com/folke/snacks.nvim/issues/2816
		- [^20]: https://github.com/iamcco/markdown-preview.nvim/blob/master/README.md?plain=1
		- [^21]: https://github.com/iamcco/markdown-preview.nvim/pull/655
		- [^23]: https://github.com/selimacerbas/mdkite.nvim/blob/main/README.md
		- [^24]: https://github.com/selimacerbas/mdkite.nvim/blob/main/assets/index.html
		- [^26]: https://github.com/selimacerbas/mdkite.nvim
		- [^27]: https://github.com/brianhuster/live-preview.nvim
		- [^28]: https://github.com/brianhuster/live-preview.nvim/issues/312
		- [^29]: https://github.com/toppair/peek.nvim
		- [^30]: https://formulae.brew.sh/formula/deno
		- [^31]: https://github.com/toppair/peek.nvim/issues
		- [^32]: https://github.com/OXY2DEV/markview.nvim/blob/main/CHANGELOG.md
		- [^33]: https://github.com/OXY2DEV/markview.nvim
		- [^34]: https://github.com/3rd/diagram.nvim
		- [^36]: https://github.com/3rd/image.nvim
		- [^37]: https://ghostty.org/docs/install/release-notes/1-4-0?pubDate=20261102
		- [^38]: https://github.com/lancekrogers/mermaider.nvim/blob/main/README.md
		- [^40]: https://github.com/3rd/image.nvim/blob/master/CHANGELOG.md
		- [^42]: https://github.com/lukilabs/beautiful-mermaid/blob/main/README.md
		- [^47]: https://github.com/3rd/image.nvim/releases
